"""Draws the profile: the terminal card and the four project cards, dark and light, in assets/.

Edit INFO and PROJECTS below, then push: the GitHub Action runs this file. No packages are needed.
Lines are ("Label", "value"); a plain string is a section title; None is an empty line.
"""
import json
import os
import re
import urllib.request
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
USER = "Muh-7"
HOST = "muhammad@alsehoum"

INFO = [
    ("Role", "AI Engineer"),
    ("Focus", "Computer Vision, Bio-AI, MLOps"),
    ("OS", "Linux"),
    ("Editor", "VS Code"),
    None,
    ("Languages.Code", "Python"),
    ("Languages.Real", "Arabic, English"),
    ("Libraries", "OpenCV, TensorFlow, NumPy, YOLOv8"),
    None,
    "Projects",
    ("AR.Word.Search", "OpenCV + NumPy, no ML"),
    ("Sign.Language", "MobileNetV3, 11,000 images"),
    ("DNA.Analyzer", "what one mutation changes"),
    ("Traffic.Speed", "YOLOv8 + ByteTrack"),
    ("MiniNN", "neural network in pure NumPy"),
    None,
    "Contact",
    ("Email", "muhammad.alsehoum2000@gmail.com"),
    ("LinkedIn", "muhammad-alsehoum-7ab688294"),
    None,
    "GitHub",
    ("Repositories", "{repos}"),
    ("Followers", "{followers}"),
]

# file name, title, description (at most 40 characters), tools
PROJECTS = [
    ("ar", "AR Word Search", "Finds words live on a printed sheet", "OpenCV, NumPy"),
    ("sign", "Sign Language", "Reads signs 0 to 10 from a webcam", "TensorFlow, MobileNetV3"),
    ("dna", "DNA Analyzer", "Shows what one mutation changes", "AlphaGenome, Gradio"),
    ("traffic", "Traffic Speed", "Estimates vehicle speed from video", "YOLOv8, ByteTrack"),
]

THEMES = {
    "dark": dict(bg="#0b0f14", edge="#26303b", text="#d7dee7", soft="#a3b0bd", dim="#465361", label="#ffb454", value="#8fd0ff", art=["#4d5d6d", "#718394", "#9badbd", "#cbd6e0", "#ffffff"], green="#3dff8b", ink="#06120a"),
    "light": dict(bg="#f7f8fa", edge="#d5dbe2", text="#1b222b", soft="#4d5965", dim="#b3bcc6", label="#a8480a", value="#0b57b0", art=["#c3cbd4", "#929da9", "#5f6b78", "#343f4b", "#0c1218"], green="#0a8f4a", ink="#ffffff"),
}
COLS = 58                                   # characters in one line of information
CW, LH, FS = 8.7, 21, 14.5                  # character width, line height, font size
ACW, ALH, AFS = 4.9, 8.82, 7.84            # the same for the portrait
FONT = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


# characters of the portrait from thin to dense; each group has its own colour in THEMES["art"]
TONES = [".`-,':~;", '!*+/\\=><|', ')(?tcisxzv', 'n#oaeXkZw8%&U', 'dqbpO0mM$WBQ@']


def stats():
    """Public numbers from the GitHub API; the numbers already in the card if it does not answer."""
    try:
        req = urllib.request.Request(f"https://api.github.com/users/{USER}")
        if os.getenv("GH_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
        d = json.load(urllib.request.urlopen(req, timeout=20))
        return {"repos": d["public_repos"], "followers": d["followers"]}
    except Exception as e:
        print("GitHub API:", e)
        old = HERE / "assets/card-dark.svg"
        m = re.search(r"repos=(\d+) followers=(\d+)", old.read_text(encoding="utf-8")) if old.exists() else None
        return {"repos": m[1], "followers": m[2]} if m else {"repos": 32, "followers": 14}


def line(parts, x, y, i, t):
    """One row of text. textLength keeps the columns straight in every font."""
    n = sum(len(s) for s, _ in parts)
    bold = {"text": ' font-weight="700"'}
    spans = "".join(f'<tspan fill="{t[c]}"{bold.get(c, "")}>{escape(s)}</tspan>' for s, c in parts)
    return f'<text class="r" style="animation-delay:{0.25 + i * 0.045:.2f}s" x="{x:g}" y="{y:g}" textLength="{n * CW:.1f}">{spans}</text>'


def shade(s, colors):
    """Colour every run of characters of the same density."""
    level = {ch: i for i, group in enumerate(TONES) for ch in group}
    out, last = [], None
    for ch in s:
        k = level.get(ch, last or 0)
        if k != last:
            out.append(("</tspan>" if last is not None else "") + f'<tspan fill="{colors[k]}">')
            last = k
        out.append(escape(ch))
    return "".join(out) + "</tspan>"


def card(theme, st):
    t = THEMES[theme]
    art = (HERE / f"portrait-{theme}.txt").read_text(encoding="utf-8").rstrip("\n").split("\n")
    aw, ah = max(map(len, art)) * ACW, len(art) * ALH
    rows = len(INFO) + 1
    H = max(rows * LH + 56, ah + 100)
    ax, ay = 46, (H - ah) / 2 + 12
    ix = ax + aw + 52
    W = ix + COLS * CW + 32
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" font-family="{FONT}">',
         "<title>Muhammad Alsehoum, AI Engineer</title>",
         f'<!-- repos={st["repos"]} followers={st["followers"]} -->',
         "<style>text{white-space:pre}@media (prefers-reduced-motion:no-preference){.r{animation:r .25s both}.b{animation:r .4s 1.5s both}"
         ".c{animation:c 1.1s steps(1) infinite}@keyframes r{from{opacity:0}}@keyframes c{50%{opacity:0}}}</style>",
         f'<rect x="1" y="1" width="{W - 2:.0f}" height="{H - 2:.0f}" rx="14" fill="{t["bg"]}" stroke="{t["edge"]}" stroke-width="2"/>',
         f'<g font-size="{AFS}">']
    for i, s in enumerate(art):
        body = s.lstrip(" ")
        if body:
            x = ax + (len(s) - len(body)) * ACW
            o.append(f'<text class="r" style="animation-delay:{i * 0.022:.2f}s" x="{x:g}" y="{ay + (i + .8) * ALH:.1f}" '
                     f'textLength="{len(body) * ACW:g}" xml:space="preserve">{shade(body, t["art"])}</text>')
    bx, by = ax - 14, ay - 12                # the detection box around the face
    o.append(f'</g><g class="b"><rect x="{bx}" y="{by:.1f}" width="{aw + 28:g}" height="{ah + 24:g}" fill="none" stroke="{t["green"]}" stroke-width="2.5"/>'
             f'<rect x="{bx - 1.25}" y="{by - 23:.1f}" width="86" height="23" fill="{t["green"]}"/>'
             f'<text x="{bx + 8}" y="{by - 7:.1f}" font-size="14.5" font-weight="700" fill="{t["ink"]}" textLength="69.6">muhammad</text></g>')
    o.append(f'<g font-size="{FS}">')
    y = (H - rows * LH) / 2 + 15
    o.append(line([(HOST, "text"), (" " + "-" * (COLS - len(HOST) - 1), "dim")], ix, y, 0, t))
    for i, row in enumerate(INFO, 1):
        y += LH
        if row is None:
            continue
        if isinstance(row, str):
            o.append(line([(row, "text"), (" " + "-" * (COLS - len(row) - 1), "dim")], ix, y, i, t))
            continue
        label, value = row[0], row[1].format(**st)
        dots = COLS - len(label) - len(value) - 3
        if dots < 1:
            raise SystemExit(f"too long, shorten it by {1 - dots} characters: {label}: {value}")
        o.append(line([(label, "label"), (": ", "dim"), ("." * dots + " ", "dim"), (value, "value")], ix, y, i, t))
    o.append(f'</g><rect class="c" x="{ix}" y="{y + 9:.1f}" width="{CW}" height="3" fill="{t["green"]}"/></svg>')
    return "".join(o)


def project(theme, title, about, tools):
    t = THEMES[theme]
    W, H, cw = 590, 170, 0.6                 # a monospace character is 0.6 of the font size wide

    def row(s, y, size, color, weight=400):
        if len(s) * size * cw > W - 64:
            raise SystemExit(f"too long for a project card: {s}")
        return (f'<text x="32" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" '
                f'textLength="{len(s) * size * cw:.1f}">{escape(s)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="{FONT}">'
            f"<title>{escape(title)}. {escape(about)}</title>"
            f'<rect x="2" y="2" width="{W - 4}" height="{H - 12}" rx="14" fill="{t["bg"]}" stroke="{t["edge"]}" stroke-width="2"/>'
            + row(title, 55, 30, t["text"], 700) + row(about, 93, 21.5, t["soft"]) + row(tools, 130, 19, t["value"]) + "</svg>")


if __name__ == "__main__":
    s = stats()
    (HERE / "assets").mkdir(exist_ok=True)
    for name in THEMES:
        (HERE / f"assets/card-{name}.svg").write_text(card(name, s), encoding="utf-8")
        for file, *info in PROJECTS:
            (HERE / f"assets/{file}-{name}.svg").write_text(project(name, *info), encoding="utf-8")
    print("cards drawn:", s)
