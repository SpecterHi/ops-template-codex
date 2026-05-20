from __future__ import annotations

import json
import unittest

from gxd_subagent_shim.backend import build_backend_cmd
from gxd_subagent_shim.io import extract_thread_id, try_parse_json


class CodexCompatTests(unittest.TestCase):
    def test_extract_thread_id_from_codex_jsonl(self) -> None:
        stdout = "\n".join(
            [
                json.dumps({"type": "thread.started", "thread_id": "019e441b-1fcd"}),
                json.dumps({"type": "turn.started"}),
                json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": "OK"}}),
            ]
        )
        payload, err = try_parse_json(stdout)

        self.assertIsNone(err)
        self.assertEqual(extract_thread_id(payload), "019e441b-1fcd")

    def test_codex_exec_resume_argument_order(self) -> None:
        cmd = build_backend_cmd("codex", "resume", "continue work", "019e441b-1fcd")

        self.assertEqual(cmd[:3], ["codex", "exec", "resume"])
        self.assertIn("--json", cmd)
        self.assertEqual(cmd[-2:], ["019e441b-1fcd", "continue work"])


if __name__ == "__main__":
    unittest.main()
