import io
import os
import runpy
import subprocess
import sys
import unittest
from contextlib import ExitStack, redirect_stdout
from pathlib import Path
from unittest.mock import patch


CLI = Path(__file__).resolve().parents[1] / "quickclip.py"


class TestClipExitStatus(unittest.TestCase):
    def test_exit_status_reflects_all_requested_cuts(self):
        cases = (((0, 0), 0), ((1, 0), 1), ((1, 1), 1))
        for returncodes, expected in cases:
            with self.subTest(returncodes=returncodes):
                self.assertEqual(self.run_cli(returncodes), expected)

    def run_cli(self, returncodes):
        video = "synthetic.mp4"
        argv = [str(CLI), video, "0:00-0:01, 0:01-0:02"]
        results = [
            subprocess.CompletedProcess([], code, stderr=b"synthetic ffmpeg error\n")
            for code in returncodes
        ]
        isfile = os.path.isfile
        with ExitStack() as stack:
            stack.enter_context(patch.object(sys, "argv", argv))
            stack.enter_context(patch.dict(sys.modules, {"static_ffmpeg": None}))
            stack.enter_context(
                patch.object(os.path, "isfile", side_effect=lambda path: path == video or isfile(path))
            )
            stack.enter_context(patch.object(os, "makedirs"))
            run = stack.enter_context(patch.object(subprocess, "run", side_effect=results))
            stack.enter_context(redirect_stdout(io.StringIO()))
            try:
                runpy.run_path(str(CLI), run_name="__main__")
            except SystemExit as exc:
                status = exc.code
            else:
                status = 0

        self.assertEqual(run.call_count, len(returncodes))
        return status
