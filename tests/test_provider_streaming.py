import json
import unittest
from unittest.mock import patch

from core.provider import KoboldCppClient, ProviderError


class FakeStreamingResponse:
    def __init__(self, lines):
        self.lines = lines

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False

    def __iter__(self):
        return iter(self.lines)

    def read(self):
        return b"".join(self.lines)


def sse_line(payload):
    return ("data: " + json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8")


class StreamingProviderTests(unittest.TestCase):
    def setUp(self):
        self.client = KoboldCppClient(
            api_base_url="http://127.0.0.1:5001/v1",
            model_name="local-model",
        )

    @patch("core.provider.urlopen")
    def test_streams_text_chunks_and_returns_complete_answer(self, mock_urlopen):
        mock_urlopen.return_value = FakeStreamingResponse([
            b": keep-alive\n",
            sse_line({"choices": [{"delta": {"role": "assistant"}}]}),
            sse_line({"choices": [{"delta": {"content": "Olá, "}}]}),
            sse_line({"choices": [{"delta": {"content": "mundo!"}}]}),
            sse_line({"choices": [{"delta": {}, "finish_reason": "stop"}]}),
            b"data: [DONE]\n",
        ])
        received = []

        answer = self.client.chat(
            [{"role": "user", "content": "Diga oi"}],
            on_token=received.append,
        )

        self.assertEqual(answer, "Olá, mundo!")
        self.assertEqual(received, ["Olá, ", "mundo!"])
        request = mock_urlopen.call_args.args[0]
        payload = json.loads(request.data.decode("utf-8"))
        self.assertTrue(payload["stream"])
        self.assertFalse(payload["chat_template_kwargs"]["enable_thinking"])
        self.assertEqual(request.get_header("Accept"), "text/event-stream")
        self.assertEqual(mock_urlopen.call_count, 1)

    @patch("core.provider.urlopen")
    def test_request_can_enable_thinking_for_technical_work(self, mock_urlopen):
        mock_urlopen.return_value = FakeStreamingResponse([
            sse_line({"choices": [{"delta": {"content": "Vamos por partes."}}]}),
            b"data: [DONE]\n",
        ])

        answer = self.client.chat(
            [{"role": "user", "content": "Implemente uma função."}],
            on_token=lambda chunk: None,
            enable_thinking=True,
        )

        request = mock_urlopen.call_args.args[0]
        payload = json.loads(request.data.decode("utf-8"))
        self.assertEqual(answer, "Vamos por partes.")
        self.assertTrue(payload["chat_template_kwargs"]["enable_thinking"])

    @patch("core.provider.urlopen")
    def test_request_can_override_max_tokens_for_short_replies(self, mock_urlopen):
        mock_urlopen.return_value = FakeStreamingResponse([
            sse_line({"choices": [{"delta": {"content": "Oi!"}}]}),
            b"data: [DONE]\n",
        ])

        answer = self.client.chat(
            [{"role": "user", "content": "Oi"}],
            on_token=lambda chunk: None,
            max_tokens=24,
        )

        request = mock_urlopen.call_args.args[0]
        payload = json.loads(request.data.decode("utf-8"))
        self.assertEqual(answer, "Oi!")
        self.assertEqual(payload["max_tokens"], 24)

    @patch("core.provider.urlopen")
    def test_reasoning_only_stream_fails_without_second_generation(self, mock_urlopen):
        mock_urlopen.return_value = FakeStreamingResponse([
            sse_line({"choices": [{"delta": {"reasoning_content": "pensamento oculto"}}]}),
            b"data: [DONE]\n",
        ])
        received = []

        with self.assertRaisesRegex(ProviderError, "Nenhuma segunda geração"):
            self.client.chat(
                [{"role": "user", "content": "Diga oi"}],
                on_token=received.append,
            )

        self.assertEqual(received, [])
        self.assertEqual(mock_urlopen.call_count, 1)

    @patch("core.provider.urlopen")
    def test_think_tags_are_removed_even_when_split_between_chunks(self, mock_urlopen):
        mock_urlopen.return_value = FakeStreamingResponse([
            sse_line({"choices": [{"delta": {"content": "Olá! "}}]}),
            sse_line({"choices": [{"delta": {"content": "<thi"}}]}),
            sse_line({"choices": [{"delta": {"content": "nk>raciocínio privado"}}]}),
            sse_line({"choices": [{"delta": {"content": " não exibir</thi"}}]}),
            sse_line({"choices": [{"delta": {"content": "nk> Tudo certo por aqui."}}]}),
            b"data: [DONE]\n",
        ])
        received = []

        answer = self.client.chat(
            [{"role": "user", "content": "Como vai?"}],
            on_token=received.append,
        )

        self.assertEqual(answer, "Olá!  Tudo certo por aqui.")
        self.assertEqual("".join(received), answer)
        self.assertNotIn("raciocínio privado", "".join(received))
        self.assertEqual(mock_urlopen.call_count, 1)

    @patch("core.provider.urlopen")
    def test_stream_with_unclosed_think_block_does_not_leak_reasoning(self, mock_urlopen):
        mock_urlopen.return_value = FakeStreamingResponse([
            sse_line({"choices": [{"delta": {"content": "<think>segredo interno sem fechamento"}}]}),
            b"data: [DONE]\n",
        ])
        received = []

        with self.assertRaises(ProviderError):
            self.client.chat(
                [{"role": "user", "content": "Diga oi"}],
                on_token=received.append,
            )

        self.assertEqual(received, [])
        self.assertEqual(mock_urlopen.call_count, 1)

    @patch("core.provider.urlopen")
    def test_non_stream_response_also_removes_think_block(self, mock_urlopen):
        payload = {
            "choices": [{
                "message": {
                    "role": "assistant",
                    "content": "<think>análise interna</think>Resposta final."
                }
            }]
        }
        mock_urlopen.return_value = FakeStreamingResponse([
            json.dumps(payload).encode("utf-8")
        ])

        answer = self.client.chat([{"role": "user", "content": "Diga oi"}])

        self.assertEqual(answer, "Resposta final.")
        self.assertEqual(mock_urlopen.call_count, 1)


if __name__ == "__main__":
    unittest.main()
