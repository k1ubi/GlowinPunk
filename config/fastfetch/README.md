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

Copies the configs, logos and `build.py` to `~/.config/fastfetch/`. The active
config is `config.jsonc`, which uses fastfetch's built-in Kali logo.

## Requirements

- fastfetch 2.x (tested on 2.72) and a truecolor terminal (`COLORTERM=truecolor`).
- A Nerd Font or a terminal that ships Nerd Font symbols (Ghostty does) for
  the row icons.

## Logo variants

Each variant is a ready config; switch by copying it over `config.jsonc`, or
try one without switching: `fastfetch -c ~/.config/fastfetch/config-aliante.jsonc`.

| Variant | Logo | Build |
|---|---|---|
| `kali` (default) | fastfetch's built-in Kali logo, recolored neon | `python3 build.py kali` |
| `aliante` | the hacker emblem: Game of Life glider, glowing live cells | `python3 build.py aliante` |
| `apple` | macOS logo with diagonal gradient and scanlines | `python3 build.py` |

## Tweaking

`build.py` generates `logo.ansi` and `config.jsonc`. Edit the gradient
`STOPS`, the `ROWS` list or the bar styling at the top, then:

```bash
python3 ~/.config/fastfetch/build.py
```

The logo is built from fastfetch's built-in macOS logo; change `--logo macos`
in `build.py` for another distro.
