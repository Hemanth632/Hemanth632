"""Generate the desktop and mobile Vision Vault profile illustrations."""
from html import escape
from math import cos, sin, tau
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rect(x, y, w, h, fill, radius=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" {extra}/>'


def text(x, y, value, size, fill, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(value)}</text>'


def line(d, color, width=1, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>'


def circle(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def cube(x, y, scale=1, color="#b9efc6"):
    return (f'<g transform="translate({x} {y}) scale({scale})">' +
            line("M12 1 23 7v12l-11 6L1 19V7Z M1 7l11 6 11-6 M12 13v12 "
                 "M6.5 4l11 6v6l-5.5 3-5.5-3v-6l11-6", color, 1.6,
                 'stroke-linejoin="round"') + '</g>')


def thumbnail(kind, x, y, w, h):
    palettes = {
        "flight": ("#408da7", "#bde1d4", "#508f9e"),
        "harbor": ("#79456f", "#f5ae75", "#515a80"),
        "garden": ("#507662", "#c7d69b", "#658d68"),
        "drive": ("#619da6", "#f2ca94", "#b88965"),
    }
    sky, horizon, land = palettes[kind]
    art = f'<defs><linearGradient id="sky-{kind}" x2="0" y2="1"><stop stop-color="{sky}"/><stop offset="1" stop-color="{horizon}"/></linearGradient></defs>'
    art += rect(0, 0, 200, 110, f"url(#sky-{kind})")
    art += circle(157, 24, 13, "#ffe2a7")
    art += f'<path d="M0 68 25 48 44 59 70 39 98 62 128 48 159 61 184 47 200 55v55H0Z" fill="{land}"/>'
    if kind == "flight":
        art += '<path d="M0 84 33 69 62 77 95 64 127 78 164 66 200 75v35H0Z" fill="#35778b"/>'
        art += '<g transform="translate(25 20) rotate(-8 70 25)"><path d="m27 25-8-17 9 1 18 17" fill="#df6550" stroke="#345569"/><path d="m72 25 21-23 8 1-10 24" fill="#e0ede0" stroke="#345569"/><path d="M4 25 106 21q19 0 31 9-5 6-17 7L20 38 4 32Z" fill="#f8f0d9" stroke="#345569" stroke-width="1.5"/><path d="m12 33 110-2-7 5L20 38Z" fill="#d96d50"/><path d="m62 32 28 2-24 19-9 1 12-18Z" fill="#b3c9c7" stroke="#345569"/><path d="m116 23 8 2 6 5-14-1Z" fill="#31566b"/></g>'
        for i in range(8):
            art += circle(66 + i*6, 46, 1.2, "#33556a")
    elif kind == "harbor":
        art += rect(0, 66, 200, 44, "#454971")
        art += line("M7 80h29m116-6h35M16 96h38m91-3h44", "#e6a783", 1.1)
        art += '<path d="M49 78h105l-13 13H63Z" fill="#342d4d"/><path d="M101 12v66M70 30v48" stroke="#513b50" stroke-width="2"/><path d="m97 17-26 55h26Z" fill="#ffe2af"/><path d="m105 19 27 53h-27Z" fill="#f8cb9e"/><path d="m67 35-18 38h18Z" fill="#edb28c"/>'
    elif kind == "garden":
        art += '<path d="M0 92q70-17 120-8t80-6" stroke="#63503b" stroke-width="6" fill="none"/><path d="m89 65-25 34 39-29" fill="#34678b"/><path d="M74 58q-3-24 20-36 14-11 28 2 13 16 3 33-14 24-39 19Z" fill="#32a49b" stroke="#355c5b"/><path d="M106 42q14-2 20 8-4 19-28 24Z" fill="#eab15b"/><path d="M76 53q9-17 29-19 10 14-16 34Z" fill="#39799b"/><path d="m121 27 18 8-15 5Z" fill="#e9a65f"/><circle cx="116" cy="27" r="3" fill="#263e3b"/>'
    else:
        art += '<path d="M0 86 200 75v35H0Z" fill="#675c50"/><path d="m0 101 200-11" stroke="#e5bd85" stroke-dasharray="12 8" stroke-width="2"/><path d="m32 72 21-11 23-5 19-18h35l23 21 15 5 6 10-7 8H32Z" fill="#d15c3a" stroke="#693d32" stroke-width="1.5"/><path d="m80 55 17-14h30l18 15Z" fill="#315462"/><circle cx="61" cy="78" r="12" fill="#303c3c"/><circle cx="144" cy="78" r="12" fill="#303c3c"/><circle cx="61" cy="78" r="6" fill="#aeb6a6"/><circle cx="144" cy="78" r="6" fill="#aeb6a6"/>'
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 200 110" preserveAspectRatio="xMidYMid slice" overflow="hidden">{art}</svg>'


def lens(x, y, scale=1):
    p = [f'<g transform="translate({x} {y}) scale({scale}) rotate(-20)">']
    for i in range(17):
        r = 13 + i*2.5
        p.append(f'<ellipse rx="{r}" ry="{r*.7:.1f}" fill="none" stroke="#9be5b7" stroke-width=".55" opacity="{.75-i*.026:.2f}"/>')
    for i in range(36):
        a = i*tau/36
        p.append(line(f'M{22*cos(a):.1f} {15*sin(a):.1f}L{52*cos(a):.1f} {36*sin(a):.1f}', "#a2edbd", .4, 'opacity=".4"'))
    p.append('<ellipse rx="14" ry="10" fill="url(#glass)" stroke="#b1f2c8" stroke-width="1.2"/><ellipse rx="9" ry="6" fill="none" stroke="#80d5aa" stroke-width=".7"/></g>')
    return "".join(p)


def icon(kind, x, y, color="#b8efc4", scale=1):
    paths = {
        "grid": "M2 2h7v7H2z M13 2h7v7h-7z M2 13h7v7H2z M13 13h7v7h-7z",
        "layers": "M1 7 11 2l10 5-10 5Z M1 12l10 5 10-5 M1 17l10 5 10-5",
        "scan": "M7 2H2v5 M15 2h5v5 M2 15v5h5 M20 15v5h-5 M8 11a3 3 0 1 0 6 0 3 3 0 1 0-6 0",
        "upload": "M11 15V2 M6 7l5-5 5 5 M2 16v5h18v-5",
        "image": "M2 3h18v16H2z M3 16l5-5 4 4 3-3 5 5 M7 8h1",
        "cpu": "M4 4h14v14H4z M8 8h6v6H8z M8 1v3m6-3v3m-6 14v3m6-3v3M1 8h3m-3 6h3m14-6h3m-3 6h3",
    }
    attributes = 'stroke-linejoin="round" stroke-linecap="round"'
    return f'<g transform="translate({x} {y}) scale({scale})">{line(paths[kind], color, 1.6, attributes)}</g>'


def card(x, y, w, kind, name, category):
    h = w*.54
    return (rect(x, y, w, h+36, "#ffffff", 7, 'stroke="#d7dfd6"') +
            thumbnail(kind, x+1, y+1, w-2, h-1) +
            text(x+8, y+h+15, name, 10, "#17292b", 'font-weight="700"') +
            rect(x+8, y+h+20, 57, 12, "#e4f1e3", 6) +
            text(x+13, y+h+29, category, 8, "#376544"))


def chrome(width, height):
    s = rect(0, 0, width, height, "#17282c", 14, 'stroke="#607871" stroke-width="2"')
    s += rect(3, 3, width-6, height-6, "#f5f6f2", 12)
    s += rect(3, 3, width-6, 31, "#203438", 10)
    s += rect(3, 21, width-6, 13, "#203438")
    for i, c in enumerate(("#ed7971", "#e4ac5c", "#70c795")):
        s += circle(15+i*13, 18, 3.6, c)
    s += rect(width*.32, 9, width*.43, 18, "#30464a", 5)
    s += text(width*.535, 21, "localhost:8000", 9, "#c0d4cc", 'text-anchor="middle"')
    return s


def desktop_screen(view):
    s = chrome(500, 540)
    s += rect(3, 34, 106, 503, "#142326", 0)
    s += cube(12, 48, .7) + text(32, 61, "Vision Vault", 11.5, "#f0f7ef", 'font-weight="700"')
    s += text(13, 90, "WORKSPACE", 8, "#8fa69b", 'letter-spacing="1"')
    nav = [("grid", "Overview"), ("layers", "Image library"), ("scan", "Analyze image")]
    for i, (symbol, label) in enumerate(nav):
        y = 102+i*30
        if i == view:
            s += rect(8, y, 96, 25, "#30453e", 5)
            s += rect(8, y+3, 2, 19, "#b9efc6", 1)
        s += icon(symbol, 14, y+6, "#b9efc6" if i == view else "#a5b9af", .56)
        s += text(31, y+16, label, 9.5, "#d2e9d6" if i == view else "#bfcec7")
    s += rect(9, 462, 94, 60, "#223531", 7, 'stroke="#39504b"')
    s += icon("cpu", 16, 469, "#b9efc6", .65)
    s += text(16, 498, "Vision Transformer", 9, "#e8f2e8", 'font-weight="700"')
    s += text(16, 512, "ViT Small", 8, "#a9bcb3")
    s += rect(109, 34, 388, 35, "#fafbf7")
    names = ("Overview", "Image library", "Analyze image")
    s += text(122, 55, "Workspace  ›", 10, "#657677")
    s += text(194, 55, names[view], 10, "#17292b", 'font-weight="700"')
    s += circle(480, 51, 10, "#dcebdc") + text(480, 54, "VV", 7, "#31513d", 'text-anchor="middle" font-weight="700"')
    if view == 0:
        s += rect(120, 80, 365, 141, "url(#hero)", 11)
        s += text(132, 99, "COMPUTER VISION WORKSPACE", 8, "#b9efc6", 'letter-spacing=".7" font-weight="700"')
        s += text(132, 128, "Explore your", 23, "#f1f8ed", 'font-weight="700"')
        s += text(132, 153, "image vault.", 23, "#f1f8ed", 'font-weight="700"')
        s += text(132, 169, "Classify and discover images.", 9, "#c3d5cc")
        s += rect(132, 181, 81, 24, "#b9efc6", 5) + text(172, 197, "+ Add images", 9, "#17392a", 'text-anchor="middle" font-weight="700"')
        s += lens(413, 149, 1.15)
        for i, (value, label) in enumerate((("6", "Images"), ("6", "Categories"), ("On demand", "Model"))):
            x = 120+i*123
            s += rect(x, 231, 116, 43, "#fff", 7, 'stroke="#dce2dc"')
            s += text(x+9, 249, value, 13 if i < 2 else 11, "#17292b", 'font-weight="700"')
            s += text(x+9, 264, label, 9, "#657677")
        s += text(120, 300, "Recent images", 17, "#17292b", 'font-weight="700"')
        s += text(120, 313, "Your latest additions to the vault.", 9, "#657677")
        s += card(120, 322, 176, "flight", "Coastal flight", "Airplane")
        s += card(307, 322, 176, "harbor", "Harbor at dusk", "Ship")
        s += card(120, 467, 176, "garden", "Garden visitor", "Bird")
        s += card(307, 467, 176, "drive", "Desert drive", "Automobile")
    elif view == 1:
        s += text(120, 103, "Image library", 23, "#17292b", 'font-weight="700"')
        s += text(120, 119, "Browse and search your local collection.", 10, "#657677")
        s += rect(120, 135, 363, 28, "#ffffff", 6, 'stroke="#d5ded4"')
        s += text(130, 153, "⌕  Search names, categories or tags", 10, "#657677")
        s += rect(120, 174, 84, 19, "#e3f0e2", 10) + text(131, 187, "All categories", 9, "#366143")
        s += card(120, 205, 176, "flight", "Coastal flight", "Airplane")
        s += card(307, 205, 176, "harbor", "Harbor at dusk", "Ship")
        s += card(120, 351, 176, "garden", "Garden visitor", "Bird")
        s += card(307, 351, 176, "drive", "Desert drive", "Automobile")
    else:
        s += text(120, 103, "Analyze image", 23, "#17292b", 'font-weight="700"')
        s += text(120, 119, "Run the Vision Transformer on an image.", 10, "#657677")
        s += rect(120, 136, 365, 278, "#ffffff", 10, 'stroke="#dce2dc"')
        s += rect(133, 149, 339, 194, "#f0f6ed", 9, 'stroke="#9dbca4" stroke-dasharray="4 3"')
        s += rect(281, 177, 42, 42, "#dceedd", 10) + icon("upload", 292, 188, "#36734d", 1)
        s += text(302, 244, "Choose an image to analyze", 15, "#17292b", 'font-weight="700" text-anchor="middle"')
        s += text(302, 262, "Drop a file here or browse files", 11, "#47745a", 'text-anchor="middle"')
        s += text(302, 282, "JPEG, PNG or WebP", 10, "#657677", 'text-anchor="middle"')
        s += text(134, 368, "The model downloads on first use.", 10, "#657677")
        s += text(134, 385, "Images are processed on this computer.", 10, "#657677")
    # Round the bottom corners of the preview without hiding the content.
    s += rect(2, 2, 496, 536, "none", 13, 'stroke="#607871" stroke-width="1.5"')
    return s


def mobile_screen(view):
    s = chrome(360, 405)
    s += rect(3, 34, 354, 40, "#142326")
    s += cube(13, 44, .72) + text(38, 57, "Vision Vault", 14, "#f0f7ef", 'font-weight="700"')
    for i, symbol in enumerate(("grid", "layers", "scan")):
        x = 246+i*34
        if i == view:
            s += rect(x-4, 40, 29, 27, "#30453e", 6)
        s += icon(symbol, x, 45, "#b9efc6" if i == view else "#a5b9af", .75)
    if view == 0:
        s += rect(12, 85, 336, 120, "url(#hero)", 11)
        s += text(23, 103, "COMPUTER VISION", 9, "#b9efc6", 'letter-spacing=".8" font-weight="700"')
        s += text(23, 129, "Explore your", 23, "#f1f8ed", 'font-weight="700"')
        s += text(23, 154, "image vault.", 23, "#f1f8ed", 'font-weight="700"')
        s += rect(23, 168, 89, 23, "#b9efc6", 5) + text(67, 184, "+ Add images", 10, "#17392a", 'text-anchor="middle" font-weight="700"')
        s += lens(273, 146, .9)
        for i, (value, label) in enumerate((("6", "Images"), ("6", "Categories"), ("On demand", "Model"))):
            x = 12+i*113
            s += rect(x, 213, 107, 36, "#fff", 6, 'stroke="#dce2dc"')
            s += text(x+7, 228, value, 11, "#17292b", 'font-weight="700"') + text(x+7, 241, label, 8, "#657677")
        s += text(12, 270, "Recent images", 17, "#17292b", 'font-weight="700"')
        s += card(12, 280, 160, "flight", "Coastal flight", "Airplane")
        s += card(184, 280, 160, "harbor", "Harbor at dusk", "Ship")
    elif view == 1:
        s += text(13, 101, "Image library", 22, "#17292b", 'font-weight="700"')
        s += rect(13, 113, 334, 25, "#fff", 5, 'stroke="#d5ded4"')
        s += text(23, 130, "⌕  Search names or tags", 10, "#657677")
        s += card(13, 151, 160, "flight", "Coastal flight", "Airplane")
        s += card(185, 151, 160, "harbor", "Harbor at dusk", "Ship")
        s += card(13, 249, 160, "garden", "Garden visitor", "Bird")
        s += card(185, 249, 160, "drive", "Desert drive", "Automobile")
    else:
        s += text(13, 101, "Analyze image", 22, "#17292b", 'font-weight="700"')
        s += text(13, 117, "Run the Vision Transformer on an image.", 10, "#657677")
        s += rect(13, 132, 334, 165, "#f0f6ed", 10, 'stroke="#9dbca4" stroke-dasharray="4 3"')
        s += icon("upload", 166, 151, "#36734d", 1.2)
        s += text(180, 205, "Choose an image to analyze", 15, "#17292b", 'font-weight="700" text-anchor="middle"')
        s += text(180, 224, "Drop a file here or browse files", 11, "#47745a", 'text-anchor="middle"')
        s += text(180, 243, "JPEG, PNG or WebP", 10, "#657677", 'text-anchor="middle"')
        s += text(13, 321, "Images are processed on this computer.", 10, "#657677")
    s += rect(2, 2, 356, 401, "none", 13, 'stroke="#607871" stroke-width="1.5"')
    return s


STYLE = '''<style>
svg{--bg:#0c171e;--border:#263c46;--ink:#f1f6fb;--pale:#b1c6d1;--accent:#9de9b5;--mint:#8ef2bb;--gold:#ffca70}
text{font-family:Consolas,"Liberation Mono",monospace}
.screen text{font-family:Arial,Helvetica,sans-serif}
@media(prefers-color-scheme:light){svg{--bg:#f4faf8;--border:#b8d3cf;--ink:#102733;--pale:#48606c;--accent:#216b48;--mint:#006751;--gold:#915000}}
.scene1,.scene2,.pick0,.pick1,.pick2{opacity:0}
.pick0{opacity:1}
@media(prefers-reduced-motion:no-preference){
.scene0,.pick0{animation:phase0 18s steps(1,end) infinite}
.scene1,.pick1{animation:phase1 18s steps(1,end) infinite}
.scene2,.pick2{animation:phase2 18s steps(1,end) infinite}
.twinkle{animation:twinkle 3s ease-in-out infinite alternate}
}
@keyframes phase0{0%{opacity:1}33.333%,66.666%{opacity:0}100%{opacity:1}}
@keyframes phase1{0%{opacity:0}33.333%{opacity:1}66.666%,100%{opacity:0}}
@keyframes phase2{0%,33.333%{opacity:0}66.666%{opacity:1}100%{opacity:0}}
@keyframes twinkle{to{opacity:.35}}
</style>'''

DEFS = '''<defs>
<linearGradient id="hero" x2="1" y2="1"><stop stop-color="#162e2b"/><stop offset=".7" stop-color="#215d53"/><stop offset="1" stop-color="#17443e"/></linearGradient>
<radialGradient id="glass" cx=".35" cy=".3"><stop stop-color="#bef9d9"/><stop offset=".22" stop-color="#6adcb0"/><stop offset=".6" stop-color="#144c47"/><stop offset="1" stop-color="#122c30"/></radialGradient>
<radialGradient id="glow"><stop stop-color="#68d7a0" stop-opacity=".25"/><stop offset="1" stop-color="#68d7a0" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="var(--border)"/></pattern>
</defs>'''


def star(x, y, scale, color):
    return f'<path d="M0-7Q1-1 7 0Q1 1 0 7Q-1 1-7 0Q-1-1 0-7Z" fill="{color}" transform="translate({x} {y}) scale({scale})" class="twinkle"/>'


def desktop():
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 594" width="1120" height="594" role="img"><title>Vision Vault · Animated local computer vision workspace preview</title><desc>Overview, image analysis and library screens from the Vision Vault workspace.</desc>'
    s += STYLE + DEFS + rect(1, 1, 1118, 592, "var(--bg)", 22, 'stroke="var(--border)" stroke-width="2"')
    s += rect(622, 12, 484, 570, "url(#grid)", 26) + circle(862, 290, 240, "url(#glow)")
    for x, y, scale, c in ((647, 143, 1.5, "var(--accent)"), (1081, 100, 1, "var(--mint)"), (1090, 421, 1.8, "var(--accent)"), (646, 478, .8, "var(--gold)")):
        s += star(x, y, scale, c)
    s += text(52, 73, "03 / COMPUTER VISION", 23, "var(--gold)")
    s += text(46, 174, "Vision ", 78, "var(--ink)", 'font-weight="700" letter-spacing="-5"')
    s += text(329, 174, "Vault", 78, "var(--accent)", 'font-weight="700" letter-spacing="-5"')
    s += text(52, 235, "Classify and organize images.", 28, "var(--pale)")
    s += line("M52 272H598 M52 490H598 M67 322V442", "var(--border)", 2)
    steps = ("Explore the image vault", "Search and find similar images", "Analyze with a Vision Transformer")
    for i, step in enumerate(steps):
        y = 322+i*60
        s += circle(67, y, 8, "var(--border)") + text(98, y+9, step, 25, "var(--ink)")
        s += f'<g class="pick{i}">' + circle(67, y, 17, "var(--accent)", 'opacity=".2"') + circle(67, y, 8, "var(--accent)")
        s += text(98, y+9, step, 25, "var(--accent)") + '</g>'
    s += text(52, 550, "Python + JavaScript", 24, "var(--pale)")
    s += text(596, 550, "ViT / SQLite ↗", 23, "var(--mint)", 'text-anchor="end"')
    for view in range(3):
        # Unique IDs keep gradient definitions independent across animated screens.
        screen = desktop_screen(view).replace('id="sky-', f'id="d{view}-sky-').replace('url(#sky-', f'url(#d{view}-sky-')
        s += f'<g class="screen scene{view}" transform="translate(640 48) scale(.91)"><svg width="500" height="540" viewBox="0 0 500 540" overflow="hidden">{screen}</svg></g>'
    return s + '</svg>\n'


def mobile():
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 800" width="420" height="800" role="img"><title>Vision Vault · Mobile profile preview</title><desc>Three views of the Vision Vault workspace.</desc>'
    s += STYLE + DEFS + rect(1, 1, 418, 798, "var(--bg)", 22, 'stroke="var(--border)" stroke-width="2"')
    s += rect(12, 325, 396, 423, "url(#grid)", 20)
    s += text(32, 48, "03 / COMPUTER VISION", 18, "var(--gold)")
    s += text(29, 115, "Vision", 57, "var(--ink)", 'font-weight="700" letter-spacing="-4"')
    s += text(222, 115, "Vault", 57, "var(--accent)", 'font-weight="700" letter-spacing="-4"')
    s += text(32, 151, "Classify and organize images.", 18, "var(--pale)")
    s += line("M32 172H388 M43 209v78", "var(--border)", 2)
    for i, step in enumerate(("Explore the image vault", "Search and find similar images", "Analyze with ViT")):
        y = 210+i*38
        s += circle(43, y, 6, "var(--border)") + text(62, y+6, step, 18, "var(--ink)")
        s += f'<g class="pick{i}">' + circle(43, y, 11, "var(--accent)", 'opacity=".2"') + circle(43, y, 6, "var(--accent)") + text(62, y+6, step, 18, "var(--accent)") + '</g>'
    for view in range(3):
        screen = mobile_screen(view).replace('id="sky-', f'id="m{view}-sky-').replace('url(#sky-', f'url(#m{view}-sky-')
        s += f'<g class="screen scene{view}" transform="translate(30 332)"><svg width="360" height="405" viewBox="0 0 360 405" overflow="hidden">{screen}</svg></g>'
    s += text(32, 775, "Python + JavaScript", 15, "var(--pale)")
    s += text(388, 775, "ViT / SQLite ↗", 15, "var(--mint)", 'text-anchor="end"')
    return s + '</svg>\n'


def source_button():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 412 74" width="412" height="74" role="img">'
            '<title>View Vision Vault source</title>' + rect(0, 0, 412, 74, "#9de9b5", 16) +
            text(206, 47, "> View source ↗", 28, "#17392a", 'text-anchor="middle" font-family="Consolas, Liberation Mono, monospace" font-weight="700"') +
            '</svg>\n')


if __name__ == "__main__":
    (ROOT / "vision-vault.svg").write_text(desktop(), encoding="utf-8")
    (ROOT / "vision-vault-mobile.svg").write_text(mobile(), encoding="utf-8")
    (ROOT / "vision-vault-source.svg").write_text(source_button(), encoding="utf-8")
