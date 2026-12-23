# Contributing to quickclip

Thanks for helping. quickclip is one Python file, so it's a good first project. I read every issue and pull request myself.

**Not sure where to start?** Open an issue and tell me what you want to change. For anything bigger than a small fix, please do that before you write code, so your time isn't wasted.

## Set it up

You need Python 3.9 or newer.

```bash
git clone https://github.com/YOUR_NAME/quickclip
cd quickclip
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

If you don't have ffmpeg, quickclip downloads it the first time it runs.

## Test a change

From the repository root, install pytest and run the timestamp parser tests:

```bash
python -m pip install pytest
python -m pytest tests/test_timestamps.py
```

These tests do not need FFmpeg or a video file. For changes to clip output,
also make a two-minute test video and cut it:

```bash
ffmpeg -f lavfi -i testsrc2=s=1280x720:r=30:d=120 -f lavfi -i sine=440:d=120 -shortest test.mp4

python quickclip.py test.mp4 "0:05-0:10, 1:00-1:03.5"
python quickclip.py test.mp4 "0:05-0:10" --vertical --out vertical
```

You should get two clips in `cuts/` (5 s and 3.5 s, with sound) and one 1080x1920 clip in `vertical/`. The test pattern shows a running clock, so you can check that a clip starts where you asked.

`*.mp4` files are git-ignored, so test videos won't end up in your commit.

## How the code is laid out

Everything is in `quickclip.py`:

- `time_to_seconds` and `parse_timestamps` turn text into start and end times
- `cut` builds and runs one ffmpeg command per clip
- `main` reads the command line

## Send a pull request

1. Fork this repo and make a branch: `git checkout -b short-name-of-the-change`.
2. Keep it to one change. Two fixes are easier to review as two pull requests.
3. Run the checks above and say in the pull request what you ran and what you saw.
4. Update the README if a command, setting or default changes.

If you used an AI tool, that's fine. Please read and test the result yourself first, because I'll ask you about it.

By contributing, you agree that your work is released under this project's [MIT license](LICENSE).
