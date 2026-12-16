# fastfetch — GlowinPunk theme

Neon cyberpunk [fastfetch](https://github.com/fastfetch-cli/fastfetch) layout
that matches the Ghostty theme: cyan → violet → magenta truecolor gradient on
the logo (with CRT scanlines) and on the row labels, glyph icons, `▰▱` usage
bars for memory / swap / disk / battery, and your terminal's own ANSI palette
as the color strip.

## Install

```bash
bash config/fastfetch/install.sh
```

Copies `config.jsonc`, `logo.ansi` and `build.py` to `~/.config/fastfetch/`.

## Requirements

- fastfetch 2.x (tested on 2.72) and a truecolor terminal (`COLORTERM=truecolor`).
- A Nerd Font or a terminal that ships Nerd Font symbols (Ghostty does) for
  the row icons.

## Tweaking

`build.py` generates `logo.ansi` and `config.jsonc`. Edit the gradient
`STOPS`, the `ROWS` list or the bar styling at the top, then:

```bash
python3 ~/.config/fastfetch/build.py
```

The logo is built from fastfetch's built-in macOS logo; change `--logo macos`
in `build.py` for another distro.
