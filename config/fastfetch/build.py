#!/usr/bin/env python3
"""Regenerates logo.ansi and config.jsonc for the neon fastfetch theme.
Run: python3 ~/.config/fastfetch/build.py   (needs fastfetch on PATH)
Tweak STOPS / row lists below, rerun, done. config.jsonc is also fine to edit by hand."""
import json, subprocess, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# neon sweep: cyan -> electric blue -> violet -> magenta -> hot pink -> orange -> yellow
STOPS = [(47, 243, 255), (61, 123, 255), (140, 92, 255), (255, 43, 214), (255, 79, 138), (255, 154, 60), (255, 225, 74)]
FG = "38;2;242;247;255"      # value text, near-white
DIM = "38;2;123;138;174"     # frame / separators

def grad(t):
    t = min(max(t, 0.0), 1.0) * (len(STOPS) - 1)
    i = min(int(t), len(STOPS) - 2)
    f = t - i
    a, b = STOPS[i], STOPS[i + 1]
    return tuple(round(a[k] + (b[k] - a[k]) * f) for k in range(3))

def mix(c, f, to=(255, 255, 255)):
    return tuple(round(c[k] + (to[k] - c[k]) * f) for k in range(3))

def sgr(c, bold=False):
    return ("1;" if bold else "") + "38;2;%d;%d;%d" % c

def esc(c, bold=False):
    return "\x1b[%sm" % sgr(c, bold)

# ---- logo: macOS apple, diagonal gradient + CRT scanlines ----
raw = subprocess.run(["fastfetch", "-c", "none", "--structure", "Break", "--logo", "macos", "--pipe", "true"],
                     capture_output=True, text=True, check=True).stdout.rstrip("\n").split("\n")
W = max(len(l) for l in raw)
H = len(raw)
out = []
for y, line in enumerate(raw):
    s = ""
    for x, ch in enumerate(line.ljust(W)):
        if ch == " ":
            s += ch
            continue
        c = grad(x / W * 0.55 + y / H * 0.45)
        if ch in ".,;:'\"*":                  # edge of the tube: white-hot core
            r, g, b = mix(c, 0.55)
        else:                                 # glowing fill: saturated, slightly dim
            r, g, b = (round(v * 0.86) for v in c)
        if y % 3 == 2:                        # scanline: every 3rd row a touch dimmer
            r, g, b = (round(v * 0.72) for v in (r, g, b))
        s += esc((r, g, b), bold=True) + ch
    out.append(s + "\x1b[0m")
open(os.path.join(HERE, "logo.ansi"), "w").write("\n".join(out) + "\n")

# ---- info rows: key colour walks the gradient top to bottom ----
ROWS = [  # (type, icon codepoint, label)
    ("os",        0xF179, "OS"),
    ("host",      0xF108, "HOST"),
    ("kernel",    0xF013, "KERNEL"),
    ("uptime",    0xF017, "UPTIME"),
    ("packages",  0xF187, "PKGS"),
    ("shell",     0xF120, "SHELL"),
    ("terminal",  0xF121, "TERM"),
    ("display",   0xF26C, "DISPLAY"),
    ("cpu",       0xF2DB, "CPU"),
    ("gpu",       0xF0E7, "GPU"),
    ("memory",    0xF1C0, "MEM"),
    ("swap",      0xF021, "SWAP"),
    ("disk",      0xF0A0, "DISK"),
    ("localip",   0xF1EB, "NET"),
    ("battery",   0xF240, "BATT"),
]
bar = lambda n, ch: "".join(esc(grad(i / (n - 1))) + ch for i in range(n)) + "\x1b[0m"
mods = [
    {"type": "title", "color": {"user": "1;" + sgr(STOPS[0]), "at": sgr(STOPS[2]), "host": "1;" + sgr((255, 79, 216))}},
    {"type": "custom", "format": bar(38, "━")},
]
n = len(ROWS)
for i, (t, icon, label) in enumerate(ROWS):
    c = grad(i / (n - 1))
    m = {"type": t, "key": "%s  %s" % (chr(icon), label), "keyColor": sgr(c, True), "outputColor": sgr(mix(c, 0.62))}
    mods.append(m)
footer = ("".join(esc(grad(i / 7)) + ch for i, ch in enumerate("\u2591\u2592\u2593\u2588\u2593\u2592\u2591\u2591"))
          + " " + esc(STOPS[3], True) + "SYSTEM " + esc(STOPS[4], True) + "ONLINE "
          + "".join(esc(grad(1 - i / 7)) + ch for i, ch in enumerate("\u2591\u2591\u2592\u2593\u2588\u2593\u2592\u2591")) + "\x1b[0m")
mods += [
    {"type": "custom", "format": bar(38, "━")},
    {"type": "colors", "symbol": "block", "paddingLeft": 0, "block": {"width": 3, "range": [0, 15]}},
    {"type": "custom", "format": footer},
]
cfg = {
    "$schema": "https://github.com/fastfetch-cli/fastfetch/raw/dev/doc/json_schema.json",
    "logo": {"type": "file-raw", "source": "~/.config/fastfetch/logo.ansi", "width": W, "height": H,
             "padding": {"top": 2, "right": 3}},
    "display": {
        "key": {"width": 11},
        "separator": " ❯ ",
        "color": {"separator": DIM},
        "bar": {"char": {"elapsed": "\u25b0", "total": "\u25b1"}, "border": {"left": "", "right": ""}, "width": 12,
                "color": {"total": DIM, "border": DIM}},
        "percent": {"type": 3, "color": {"green": sgr(STOPS[0]), "yellow": sgr(STOPS[6]), "red": sgr(STOPS[4])}},
    },
    "modules": mods,
}
open(os.path.join(HERE, "config.jsonc"), "w").write(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
print("wrote logo.ansi (%dx%d) and config.jsonc" % (W, H))
