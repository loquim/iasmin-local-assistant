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
        self.assertEqual(request.get_header("Accept"), "text/event-stream")

    @patch("core.provider.urlopen")
    def test_empty_stream_is_reported(self, mock_urlopen):
        mock_urlopen.return_value = FakeStreamingResponse([b"data: [DONE]\n"])
        with self.assertRaises(ProviderError):
            self.client.chat(
                [{"role": "user", "content": "Diga oi"}],
                on_token=lambda _chunk: None,
            )


if __name__ == "__main__":
    unittest.main()
