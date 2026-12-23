<div align="center">

# ✂️ quickclip

**Turn one long video into a stack of ready-to-post clips in a single command.**

Paste your timestamps → get frame-accurate MP4s, optionally cropped to 9:16 for Shorts, Reels and TikTok.

</div>

```bash
python quickclip.py podcast.mp4 "0:30-1:00, 4:12-4:58, 1:02:10-1:03:00" --vertical
```

## Why

Clipping long-form content means cutting dozens of segments a day. Doing it in an editor is slow, and `ffmpeg -c copy` cuts land on keyframes, so clips start late or lose audio. quickclip re-encodes each segment (H.264 + AAC, CRF 18), so cuts land where you asked and the sound stays with them.

## Features

- Timestamps as `ss`, `mm:ss` or `hh:mm:ss`, comma- or newline-separated
- `--vertical` centre-crops to 1080×1920 for short-form platforms
- `--file` reads a timestamps list (lines starting with `#` are ignored)
- Uses your ffmpeg, or downloads one on first run via `static-ffmpeg` if you don't have it
- Interactive mode if you run it with no arguments

## Install

```bash
git clone https://github.com/swarnasis154299/quickclip
cd quickclip
pip install -r requirements.txt
```

You need Python 3.9 or newer.

## Usage

```bash
python quickclip.py video.mp4 "0:30-1:00, 1:30-2:00"
python quickclip.py video.mp4 --file timestamps.example.txt --out clips --vertical
python quickclip.py video.mp4 "2:00-2:45" --crf 22      # smaller files
python quickclip.py                                     # asks for input
```

Clips are saved as `<video>_cut_01.mp4`, `<video>_cut_02.mp4`, … in `cuts/`, or in the folder you pass to `--out`. Running it again with the same names replaces the old clips.

The command exits with status `1` if any requested clip fails, but still attempts the remaining clips.

## Contributing

New contributors are welcome, and this is a small codebase to start with. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to set it up, test a change and send a pull request.

## License

MIT. See [LICENSE](LICENSE).
