# CutCue

A small offline Python tool for editors making short vertical videos. Turn plain UTF-8 SRT captions into groups of one to three words. Four words split into two pairs at the default setting.

## Try it on macOS

Open Terminal in this folder with Python 3.9+ installed. No extra packages are required.

    python3 cutcue.py example.srt short.srt --words 3

Replace example.srt with your exported captions. Choose a fresh output filename each time. Import the resulting SRT into your editor and review timing against the voice track.

The sample produces “Here's how we” followed by “edit faster.” Each gets 1.25 seconds.

## Limitations

CutCue divides each original cue evenly in time across groups. It preserves the original start and end but cannot detect spoken word boundaries. Existing overlaps remain. Very short cues may flash by. Line breaks are flattened. Use numbered plain text subtitles without styling or position tags.

## Contributing

Run `python3 -m unittest` before submitting changes. Include a small synthetic SRT example for timing bugs. Keep private client footage and transcripts out of issues.

MIT licensed.
