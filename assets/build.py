"""Draws the save screen. Edit SLOTS, then run: python3 assets/build.py"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
PAL = {"k": "#0b1020", "w": "#f4f1e6", "g": "#8b95b7", "d": "#4a5578", "y": "#ffcf5c",
       "r": "#f2545b", "l": "#ff8f8f", "n": "#5fd38d", "b": "#5aa9ff", "o": "#ff9d42"}

CAMERA = """
............
...gggg.....
..gggggg....
wwwwwwwwwwww
wwwwwwwwwryw
wwwwkkkkwwww
wwwkbbbbkwww
wwwkbwbbkwww
wwwkbbbbkwww
wwwwkkkkwwww
gggggggggggg
............"""
PENGUIN = """
....dddd....
...dddddd...
...dwddwd...
...ddoodd...
..ddwoowdd..
..dwwwwwwd..
.ddwwwwwwdd.
.ddwwwwwwdd.
.ddwwwwwwdd.
..dwwwwwwd..
...dwwwwd...
..ooo..ooo.."""
CARD = """
............
............
bbbbbbbbbbbb
bbbbbbbbbbbb
kkkkkkkkkkkk
kkkkkkkkkkkk
bbbbbbbbbbbb
byybbbbbbbbb
byybbbbwwwwb
bbbbbbbbbbbb
............
............"""
EYE = """
............
............
....wwww....
..wwwwwwww..
.wwwwnnwwww.
wwwwnkknwwww
wwwwnkknwwww
.wwwwnnwwww.
..wwwwwwww..
....wwww....
............
............"""
TOMATO = """
.....nn.....
...nnnnnn...
..rrrnnrrr..
.rrlrrrrrrr.
rrllrrrrrrrr
rrlrrrrrrrrr
rrrrrrrrrrrr
rrrrrrrrrrrr
rrrrrrrrrrrr
.rrrrrrrrrr.
..rrrrrrrr..
....rrrr...."""
PLUS = "\n" + "\n".join(["............"] * 2 + [".....dd....."] * 3 + ["..dddddddd.."] * 2
                        + [".....dd....."] * 3 + ["............"] * 2)

# file, label, name, two lines of text, language, version, last played, sprite, accent, effect
SLOTS = [
    ("slot-1", "SLOT 1", "ps5-capture-gallery", "Gets screenshots off a jailbroken PS5", "and onto your phone.",
     "C", "LV 0.1.0", "DEC 2026", CAMERA, "#5aa9ff", "flash"),
    ("slot-2", "SLOT 2", "tux", "AI agent that fixes your Linux machine.", "Comes with an undo, just in case.",
     "Python", "LV 0.1.2", "OCT 2026", PENGUIN, "#ffcf5c", "bob"),
    ("slot-3", "SLOT 3", "project-wakeru", "Credit card challenger app from uni.", "Full setup guide: \"run app i guess\"",
     "Flutter", "LV ???", "JAN 2023", CARD, "#b58cff", ""),
    ("slot-4", "SLOT 4", "blinkyblink", "Spots blinks through your webcam.", "You get 40 frames, so blink quickly.",
     "Python", "LV ???", "OCT 2022", EYE, "#5fd38d", "blink"),
    ("slot-5", "SLOT 5", "tomato-delivery", "SAVE DATA CORRUPTED", "Dev notes: \"yeah this did not happen.\"",
     "React Native", "LV 0", "JUN 2023", TOMATO, "#f2545b", "glitch"),
    ("slot-6", "SLOT 6", "[ empty ]", "Exploring...", "Next side project loads here.",
     "", "", "", PLUS, "#7482ad", "pulse"),
]

FONT = {"C": "01110 10001 10000 10000 10000 10001 01110", "O": "01110 10001 10001 10001 10001 10001 01110",
        "N": "10001 11001 11001 10101 10011 10011 10001", "E": "11111 10000 10000 11110 10000 10000 11111",
        "R": "11110 10001 10001 11110 10100 10010 10001", "D": "11110 10001 10001 10001 10001 10001 11110",
        "B": "11110 10001 10001 11110 10001 10001 11110", "W": "10001 10001 10001 10101 10101 11011 10001"}

EFFECTS = {
    "flash": ".s{animation:f 5s steps(1) infinite}@keyframes f{0%,94%,100%{filter:none}96%{filter:brightness(2.2)}}",
    "bob": ".s{animation:f 1.2s steps(2) infinite}@keyframes f{50%{transform:translateY(-6px)}}",
    "blink": ".s{transform-origin:86px 75px;animation:f 4s infinite}@keyframes f{0%,90%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}",
    "glitch": ".s{animation:f 3s steps(1) infinite}@keyframes f{0%,80%,100%{transform:none}84%{transform:translateX(7px)}88%{transform:translateX(-6px)}92%{transform:translateX(3px)}}",
    "pulse": ".s{animation:f 2.4s infinite}@keyframes f{50%{opacity:.35}}",
    "": "",
}


def pixels(rows, x, y, size, color=None):
    out = []
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c not in ".0":
                out.append(f'<rect x="{x + i * size}" y="{y + j * size}" width="{size + .3}" height="{size + .3}" fill="{color or PAL[c]}"/>')
    return "".join(out)


def text(x, y, s, size, fill, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'


def svg(height, title, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" width="840" height="{height}" role="img">'
            f"<title>{escape(title)}</title><style>text{{font-family:{MONO};font-weight:600}}{css}"
            "@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
            f"{body}</svg>\n")


def header():
    word, size = "CONCERNEDBOW", 9
    x = (840 - (len(word) * 6 - 1) * size) / 2
    letters = ""
    for off, col in ((5, "#2b3a78"), (0, "#ffcf5c")):
        for i, ch in enumerate(word):
            letters += pixels(FONT[ch].split(), x + i * 6 * size + off, 44 + off, size, col)
    stars = "".join(f'<rect x="{(i * 197 + 31) % 830}" y="{(i * 83 + 17) % 254}" width="3" height="3" fill="#8b95b7" class="t{i % 3}"/>'
                    for i in range(34))
    css = (".t0{animation:t 3s infinite}.t1{animation:t 4s 1s infinite}.t2{opacity:.4}@keyframes t{50%{opacity:.1}}"
           ".c{animation:c 1.1s steps(1) infinite}@keyframes c{50%{opacity:0}}")
    mid = 'text-anchor="middle"'
    saves = sum(1 for s in SLOTS if s[5])
    corrupted = sum(1 for s in SLOTS if s[10] == "glitch")
    body = ('<rect x="2" y="2" width="836" height="260" rx="12" fill="#0b1020" stroke="#2b3a78" stroke-width="3"/>'
            + stars + letters
            + text(420, 156, f"{saves} saves found. {corrupted} corrupted.", 20, "#f4f1e6", mid)
            + text(420, 202, "> SELECT A SAVE FILE <", 22, "#5fd38d", mid + ' class="c"')
            + text(420, 242, "Do not turn off the console while side projects are saving.", 18, "#8b95b7", mid))
    return svg(264, "concernedbow, select a save file", css, body)


def slot(file, label, name, l1, l2, lang, lv, date, sprite, accent, fx):
    dash = "" if lang else ' stroke-dasharray="10 8"'
    body = (f'<rect x="2" y="2" width="836" height="146" rx="12" fill="#121a33" stroke="{accent}" stroke-width="3"{dash}/>'
            '<rect x="26" y="15" width="120" height="120" rx="8" fill="#1d2850"/>'
            f'<g class="s" shape-rendering="crispEdges">{pixels(sprite.strip().split(chr(10)), 38, 27, 8)}</g>'
            + text(170, 40, label, 17, accent)
            + text(170, 74, name, 28, "#f4f1e6")
            + text(170, 104, l1, 19, accent if fx == "glitch" else "#c3cae0")
            + text(170, 130, l2, 19, "#c3cae0"))
    if lang:
        end = 'text-anchor="end"'
        body += (text(814, 40, f"LAST PLAYED {date}", 17, "#8b95b7", end)
                 + text(814, 74, f"{lang} / {lv}", 19, accent, end))
    return svg(150, f"{label}: {name}", EFFECTS[fx], body)


if __name__ == "__main__":
    (OUT / "header.svg").write_text(header())
    for s in SLOTS:
        (OUT / f"{s[0]}.svg").write_text(slot(*s))
