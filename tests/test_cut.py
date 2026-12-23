import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import quickclip


class CutPastEndTest(unittest.TestCase):
    def test_clip_past_end_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            video = os.path.join(d, "short.mp4")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "testsrc2=s=320x180:r=10:d=3",
                            "-f", "lavfi", "-i", "sine=440:d=3", "-shortest", video], check=True)
            out = os.path.join(d, "cuts")
            ok = quickclip.cut(video, [(1, 2), (300, 310)], out)
            self.assertEqual(ok, 1)
            self.assertEqual(os.listdir(out), ["short_cut_01.mp4"])


if __name__ == "__main__":
    unittest.main()
