"""Exercise the vertical crop with a real FFmpeg installation."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "requires FFmpeg and ffprobe")
class VerticalCropTest(unittest.TestCase):
    def test_tall_video_loses_top_and_bottom_bands(self):
        with tempfile.TemporaryDirectory() as directory:
            video = Path(directory) / "tall.mp4"
            # White bands at both ends must disappear in a centred 9:16 crop.
            subprocess.run([
                "ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                "color=white:s=600x1300:r=1:d=1,drawbox=y=100:h=1100:color=black:t=fill",
                str(video),
            ], check=True)
            subprocess.run([
                sys.executable, str(Path(__file__).resolve().with_name("quickclip.py")),
                str(video), "0-1", "--vertical", "--out", directory,
            ], check=True)
            clip = Path(directory) / "tall_cut_01.mp4"
            metadata = subprocess.check_output([
                "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                "stream=width,height,sample_aspect_ratio", "-of", "json", str(clip),
            ])
            stream = json.loads(metadata)["streams"][0]
            self.assertEqual((stream["width"], stream["height"]), (1080, 1920))
            self.assertEqual(stream["sample_aspect_ratio"], "1:1")
            frame = subprocess.check_output([
                "ffmpeg", "-v", "error", "-i", str(clip), "-frames:v", "1",
                "-pix_fmt", "gray", "-f", "rawvideo", "-",
            ])
            self.assertLess(max(frame), 10)
