import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from meeting_recorder import PROJECT


class ProjectBoundaryTest(unittest.TestCase):
    def test_transcription_is_outside_boundary(self) -> None:
        self.assertEqual(PROJECT["name"], "会议监测与录音")
        self.assertIn("语音转写", PROJECT["excluded"])


if __name__ == "__main__":
    unittest.main()
