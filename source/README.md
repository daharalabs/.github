# How the profile graphics are made

`svgs.py` draws the infographics and project cards. `hero.py` and `gifs.py` render the GIFs. `kit.py` holds the colours, fonts and shared helpers.

They need Python with `fonttools`, `brotli`, `uharfbuzz`, `cairocffi` and `numpy`, plus `ffmpeg`. The font and log paths at the top of `kit.py` and in `gifs.py` point at one machine, so change them to your own copies of:

- the fonts Marcellus, Tiro Devanagari Sanskrit, Tiro Bangla and Noto Sans Chakma (all under the SIL Open Font License, from Fontsource)
- `logs/full` from [moe-lab](https://github.com/daharalabs/moe-lab), the real data behind the experts animation
