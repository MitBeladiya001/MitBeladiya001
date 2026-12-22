"""Generates the pixel-art SVGs for the GitHub profile README."""
import sys, random
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

# ---------- 5x7 pixel font ----------
F = {
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 'B':["11110","10001","10001","11110","10001","10001","11110"],
 'C':["01111","10000","10000","10000","10000","10000","01111"],
 'D':["11110","10001","10001","10001","10001","10001","11110"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'F':["11111","10000","10000","11110","10000","10000","10000"],
 'G':["01111","10000","10000","10011","10001","10001","01111"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'I':["11111","00100","00100","00100","00100","00100","11111"],
 'J':["00111","00010","00010","00010","00010","10010","01100"],
 'K':["10001","10010","10100","11000","10100","10010","10001"],
 'L':["10000","10000","10000","10000","10000","10000","11111"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'N':["10001","11001","10101","10011","10001","10001","10001"],
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'Q':["01110","10001","10001","10001","10101","10010","01101"],
 'R':["11110","10001","10001","11110","10100","10010","10001"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 'T':["11111","00100","00100","00100","00100","00100","00100"],
 'U':["10001","10001","10001","10001","10001","10001","01110"],
 'V':["10001","10001","10001","10001","10001","01010","00100"],
 'W':["10001","10001","10001","10101","10101","10101","01010"],
 'X':["10001","10001","01010","00100","01010","10001","10001"],
 'Y':["10001","10001","01010","00100","00100","00100","00100"],
 'Z':["11111","00001","00010","00100","01000","10000","11111"],
 '0':["01110","10011","10101","10101","11001","10001","01110"],
 '1':["00100","01100","00100","00100","00100","00100","01110"],
 '2':["01110","10001","00001","00110","01000","10000","11111"],
 '3':["11110","00001","00001","01110","00001","00001","11110"],
 '4':["00010","00110","01010","10010","11111","00010","00010"],
 '5':["11111","10000","11110","00001","00001","10001","01110"],
 '6':["00110","01000","10000","11110","10001","10001","01110"],
 '7':["11111","00001","00010","00100","01000","01000","01000"],
 '8':["01110","10001","10001","01110","10001","10001","01110"],
 '9':["01110","10001","10001","01111","00001","00010","01100"],
 ' ':["00000"]*7,
 '.':["00000","00000","00000","00000","00000","00000","00100"],
 ':':["00000","00100","00000","00000","00000","00100","00000"],
 '-':["00000","00000","00000","01110","00000","00000","00000"],
 '!':["00100","00100","00100","00100","00100","00000","00100"],
 '?':["01110","10001","00001","00110","00100","00000","00100"],
 '/':["00001","00001","00010","00100","01000","10000","10000"],
 '>':["01000","00100","00010","00001","00010","00100","01000"],
 '*':["00000","00100","10101","01110","10101","00100","00000"],
 '+':["00000","00100","00100","11111","00100","00100","00000"],
 '@':["01110","10001","10111","10101","10111","10000","01111"],
 '&':["01100","10010","10100","01000","10101","10010","01101"],
 "'":["00100","00100","01000","00000","00000","00000","00000"],
 '|':["00100"]*7,
}

def text_w(s, scale):
    return (len(s) * 6 - 1) * scale

def pixel_text(s, x, y, scale, fill, extra=""):
    """One <path> of squares for the whole string (small output, crisp pixels)."""
    d = []
    for i, ch in enumerate(s.upper()):
        g = F.get(ch, F['?'])
        for r, row in enumerate(g):
            for c, bit in enumerate(row):
                if bit == '1':
                    px = x + (i * 6 + c) * scale
                    py = y + r * scale
                    d.append(f"M{px} {py}h{scale}v{scale}h-{scale}z")
    return f'<path d="{"".join(d)}" fill="{fill}" {extra}/>'

def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'shape-rendering="crispEdges"><style>{style}</style>{body}</svg>')

def sprite(rows, x, y, s, palette):
    out = []
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch != '.':
                out.append(f'<rect x="{x+c*s}" y="{y+r*s}" width="{s}" height="{s}" fill="{palette[ch]}"/>')
    return "".join(out)

# ---------- HERO: walking scene with a day -> night cycle ----------
def hero():
    W, H = 960, 320
    random.seed(7)
    style = """
    .sky{animation:sky 24s linear infinite}
    @keyframes sky{0%{fill:#f6a77a}18%{fill:#8fd3f4}45%{fill:#8fd3f4}60%{fill:#c77d8f}72%{fill:#2b2d5c}92%{fill:#15172e}100%{fill:#f6a77a}}
    .night{animation:night 24s linear infinite}
    @keyframes night{0%{opacity:.15}18%{opacity:0}48%{opacity:0}66%{opacity:.35}78%{opacity:.6}92%{opacity:.6}100%{opacity:.15}}
    .stars{animation:stars 24s linear infinite}
    @keyframes stars{0%,62%{opacity:0}74%,92%{opacity:1}100%{opacity:0}}
    .tw{animation:tw 1.6s steps(2) infinite}
    .sun{animation:sun 24s linear infinite}
    @keyframes sun{0%{transform:translate(0px,150px)}15%{transform:translate(180px,40px)}35%{transform:translate(420px,0px)}55%{transform:translate(660px,40px)}68%{transform:translate(860px,170px)}100%{transform:translate(860px,170px)}}
    .moon{animation:moon 24s linear infinite}
    @keyframes moon{0%,64%{transform:translate(0px,180px)}80%{transform:translate(300px,0px)}100%{transform:translate(620px,160px)}}
    @keyframes tw{50%{opacity:.2}}
    .far{animation:scroll 60s linear infinite}
    .near{animation:scroll 30s linear infinite}
    .ground{animation:scroll 8s linear infinite}
    @keyframes scroll{to{transform:translateX(-960px)}}
    .f1{animation:f1 .5s steps(1) infinite}
    .f2{animation:f2 .5s steps(1) infinite}
    @keyframes f1{0%{opacity:1}50%{opacity:0}}
    @keyframes f2{0%{opacity:0}50%{opacity:1}}
    .bob{animation:bob .5s steps(1) infinite}
    @keyframes bob{50%{transform:translateY(-3px)}}
    .blink{animation:blink 1.2s steps(1) infinite}
    @keyframes blink{50%{opacity:0}}
    .cloud{animation:cloud 45s linear infinite}
    @keyframes cloud{from{transform:translateX(980px)}to{transform:translateX(-260px)}}
    """
    b = [f'<rect class="sky" width="{W}" height="{H}" fill="#8fd3f4"/>']
    # stars
    st = []
    for i in range(70):
        x, y = random.randrange(0, W, 4), random.randrange(0, 170, 4)
        sz = random.choice([2, 2, 4])
        delay = random.random() * 1.6
        st.append(f'<rect class="tw" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="{sz}" height="{sz}" fill="#fff"/>')
    b.append(f'<g class="stars">{"".join(st)}</g>')
    # sun & moon (blocky circles)
    def blob(cx, cy, r, fill):
        out = []
        for yy in range(-r, r + 1, 4):
            for xx in range(-r, r + 1, 4):
                if xx * xx + yy * yy <= r * r:
                    out.append(f'M{cx+xx} {cy+yy}h4v4h-4z')
        return f'<path d="{"".join(out)}" fill="{fill}"/>'
    b.append(f'<g class="sun">{blob(40, 60, 28, "#ffd166")}{blob(40, 60, 20, "#ffe29a")}</g>')
    b.append(f'<g class="moon">{blob(170, 50, 22, "#f1f1f1")}{blob(160, 44, 4, "#cfcfe0")}{blob(178, 58, 6, "#cfcfe0")}</g>')
    # clouds
    cloud = ("M0 16h12v-8h12v-8h20v8h12v8h12v8h-68z")
    for i, (y, d) in enumerate([(50, 0), (90, -18), (30, -32)]):
        b.append(f'<g class="cloud" style="animation-delay:{d}s"><path transform="translate(0 {y}) scale({1.4 - i*0.25})" d="{cloud}" fill="#ffffff" opacity=".85"/></g>')

    # parallax hills: stepped silhouettes, drawn twice for a seamless loop
    def hills(base, amp, step, color, seed):
        random.seed(seed)
        pts, x, h = [], 0, amp // 2
        heights = []
        while x < W:
            h = max(8, min(amp, h + random.choice([-step, 0, step])))
            heights.append((x, h))
            x += step * 2
        d = [f"M0 {H}"]
        for rep in (0, W):
            for x, h in heights:
                d.append(f"V{base-h}H{x+rep+step*2}")
        d.append(f"V{H}z")
        return f'<path d="{"".join(d)}" fill="{color}"/>'
    b.append(f'<g class="far">{hills(250, 110, 12, "#6c8ebf", 3)}</g>')
    # far city skyline with lit windows
    random.seed(11)
    city = []
    x = 0
    blds = []
    while x < W:
        w = random.choice([28, 36, 44, 52]); h = random.choice([28, 40, 52, 64, 36])
        blds.append((x, w, h)); x += w + random.choice([4, 8, 12])
    for rep in (0, W):
        for x, w, h in blds:
            city.append(f'<rect x="{x+rep}" y="{262-h}" width="{w}" height="{h}" fill="#3d5a80"/>')
            for wy in range(262 - h + 8, 254, 12):
                for wx in range(x + 6, x + w - 6, 10):
                    if random.random() < .35:
                        city.append(f'<rect x="{wx+rep}" y="{wy}" width="4" height="4" fill="#ffd166" opacity=".9"/>')
    b.append(f'<g class="near">{"".join(city)}</g>')
    b.append(f'<g class="near">{hills(276, 40, 8, "#2a9d8f", 5)}</g>')
    # ground tiles
    gt = [f'<rect x="0" y="276" width="{W*2}" height="44" fill="#6b4226"/>',
          f'<rect x="0" y="276" width="{W*2}" height="8" fill="#57cc99"/>']
    for gx in range(0, W * 2, 32):
        gt.append(f'<rect x="{gx}" y="284" width="16" height="4" fill="#38a3a5"/>')
        gt.append(f'<rect x="{gx+8}" y="296" width="8" height="4" fill="#7f5539"/>')
        gt.append(f'<rect x="{gx+24}" y="308" width="8" height="4" fill="#7f5539"/>')
    b.append(f'<g class="ground">{"".join(gt)}</g>')
    # night tint over the landscape
    b.append(f'<rect class="night" width="{W}" height="{H}" fill="#0b0d26" opacity="0"/>')

    # walking hero (2 frames)
    pal = {'h': '#2b2118', 's': '#f1c27d', 'e': '#1b1b1b', 't': '#4cc9f0', 'b': '#3a0ca3', 'p': '#22223b', 'k': '#111111', 'w': '#ffffff'}
    top = ["..hhhh..", ".hhhhhh.", ".hsssss.", ".hsesse.", "..ssss..", "..tttt..", ".tttttt.", "s.tttt.s", "..bbbb.."]
    leg1 = ["..p..p..", ".p....p.", "kk....kk"]
    leg2 = ["...pp...", "...pp...", "...kk..."]
    s, cx, cy = 5, 448, 276 - 12 * 5
    b.append(f'<g class="bob">{sprite(top, cx, cy, s, pal)}</g>')
    b.append(f'<g class="f1">{sprite(leg1, cx, cy + 9 * s, s, pal)}</g>')
    b.append(f'<g class="f2">{sprite(leg2, cx, cy + 9 * s, s, pal)}</g>')

    # title block
    title = "MIT BELADIYA"
    sc = 7
    tw = text_w(title, sc)
    tx, ty = (W - tw) // 2, 52
    b.append(f'<rect x="{tx-20}" y="{ty-16}" width="{tw+40}" height="{7*sc+32}" fill="#15172e"/>')
    b.append(pixel_text(title, tx + 5, ty + 5, sc, "#000000", 'opacity=".5"'))
    b.append(pixel_text(title, tx, ty, sc, "#ffd166"))
    sub = "SOFTWARE ENGINEER  ·  AGENTIC AI  ·  COMPETITIVE PROGRAMMER".replace("·", "*")
    sc2 = 2
    b.append(pixel_text(sub, (W - text_w(sub, sc2)) // 2, ty + 7 * sc + 34, sc2, "#ffffff"))
    ps = "> PRESS START"
    b.append(f'<g class="blink">{pixel_text(ps, (W - text_w(ps, 3)) // 2, 176, 3, "#ffffff")}</g>')
    (OUT / "hero.svg").write_text(svg(W, H, "".join(b), style))

# ---------- LEVEL banners ----------
ICONS = {
 'house': ["...11...", "..1111..", ".111111.", "11111111", ".1.11.1.", ".1.11.1.", ".1111111"],
 'gem':   [".111111.", "11111111", ".111111.", "..1111..", "...11...", "........", "........"],
 'sword': [".......1", "......1.", ".....1..", "1..11...", ".11.....", ".11.....", "1..1...."],
 'sign':  ["11111111", "11111111", "...11...", "...11...", "...11...", "...11...", "...11..."],
 'cup':   ["11111111", "11111111", ".111111.", "..1111..", "...11...", "..1111..", ".111111."],
 'heart': [".11..11.", "11111111", "11111111", ".111111.", "..1111..", "...11...", "........"],
 'star':  ["...11...", "...11...", "11111111", ".111111.", "..1111..", ".11..11.", "11....11"],
 'save':  ["1111111.", "1.....11", "1.....11", "11111111", "11....11", "11....11", "11111111"],
}

def banner(name, num, title, icon, color):
    label = f"LEVEL {num}  {title}" if num else title
    sc = 3
    tw = text_w(label, sc)
    W, H = tw + 110, 56
    b = [f'<rect x="4" y="4" width="{W-8}" height="{H-8}" fill="#15172e"/>',
         f'<path d="M4 0h{W-8}v4h-{W-8}zM4 {H-4}h{W-8}v4h-{W-8}zM0 4h4v{H-8}h-4zM{W-4} 4h4v{H-8}h-4z" fill="{color}"/>',
         f'<rect x="8" y="8" width="{W-16}" height="4" fill="#ffffff" opacity=".08"/>']
    rows = ICONS[icon]
    ic = "".join(f'<rect x="{22+c*4}" y="{14+r*4}" width="4" height="4" fill="{color}"/>'
                 for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == '1')
    b.append(f'<g class="ic">{ic}</g>')
    b.append(pixel_text(label, 70, (H - 7 * sc) // 2, sc, "#ffffff"))
    style = ".ic{animation:ic 1.4s steps(1) infinite}@keyframes ic{50%{transform:translateY(-3px)}}"
    (OUT / f"{name}.svg").write_text(svg(W, H, "".join(b), style))

# ---------- SKILL FORGE: gem inventory ----------
SKILLS = [
 ("LANGUAGES", "#ff5d73", ["C++", "Python", "TypeScript", "JavaScript", "C"]),
 ("BUILD", "#4cc9f0", ["React", "Next.js", "Node.js", "Express", "FastAPI", "Flask", "Pydantic"]),
 ("AI / ML", "#9b5de5", ["LangGraph", "LangChain", "Agentic AI", "RAG", "MCP", "ChromaDB", "YOLOv8", "OpenCV", "Pandas"]),
 ("DATA & OPS", "#57cc99", ["MySQL", "MongoDB", "AWS CloudWatch", "Git"]),
 ("MIND", "#ffd166", ["DSA", "System Design", "OOP", "Claude Code"]),
]

def skills():
    W = 960
    rows, y = [], 28
    style = (".g{animation:g 2.4s steps(1) infinite}@keyframes g{0%{opacity:1}50%{opacity:.55}}"
             "text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'Courier New',monospace;font-weight:700}")
    for gi, (group, color, items) in enumerate(SKILLS):
        rows.append(pixel_text(group, 28, y + 9, 2, color))
        x = 190
        line_y = y
        for ii, it in enumerate(items):
            w = int(len(it) * 8.6) + 44
            if x + w > W - 24:
                x = 190; line_y += 40
            gem = "".join(f'<rect x="{x+10+c*3}" y="{line_y+9+r*3}" width="3" height="3" fill="{color if (r, c) != (0, 1) else "#ffffff"}"/>'
                          for r, row in enumerate([".1111.", "111111", ".1111.", "..11.."]) for c, ch in enumerate(row) if ch == '1')
            rows.append(f'<rect x="{x}" y="{line_y}" width="{w}" height="30" fill="#22254a"/>'
                        f'<rect x="{x}" y="{line_y+26}" width="{w}" height="4" fill="{color}" opacity=".55"/>'
                        f'<g class="g" style="animation-delay:{(gi*0.37+ii*0.21)%2.4:.2f}s">{gem}</g>'
                        f'<text x="{x+34}" y="{line_y+20}" font-size="14" fill="#e9e9f5">{it}</text>')
            x += w + 10
        y = line_y + 52
    H = y + 4
    frame = (f'<rect width="{W}" height="{H}" fill="#15172e"/>'
             f'<path d="M0 0h{W}v4h-{W}zM0 {H-4}h{W}v4h-{W}zM0 0h4v{H}h-4zM{W-4} 0h4v{H}h-4z" fill="#3a3d6e"/>')
    (OUT / "skills.svg").write_text(svg(W, H, frame + "".join(rows), style))

# ---------- CHARACTER SHEET ----------
def sheet():
    W, H = 960, 250
    style = ("text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'Courier New',monospace;font-weight:700}"
             ".bar{transform-box:fill-box;transform-origin:left;animation:fill 1.6s steps(16) both}"
             "@keyframes fill{from{transform:scaleX(0)}}"
             ".cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}")
    b = [f'<rect width="{W}" height="{H}" fill="#15172e"/>',
         f'<path d="M0 0h{W}v4h-{W}zM0 {H-4}h{W}v4h-{W}zM0 0h4v{H}h-4zM{W-4} 0h4v{H}h-4z" fill="#3a3d6e"/>',
         f'<rect x="470" y="20" width="4" height="{H-40}" fill="#3a3d6e"/>']
    # left: identity
    b.append(pixel_text("PLAYER 1", 28, 24, 3, "#ffd166"))
    info = [("CLASS", "Software Engineer (AI stream)"), ("GUILD", "Infosys  ·  Pune, India"),
            ("ORIGIN", "Nirma University  ·  CGPA 8.70"), ("PAST", "SWE Intern @ Humantic AI"),
            ("QUEST", "Agentic AI · RAG · LangGraph")]
    for i, (k, v) in enumerate(info):
        yy = 80 + i * 30
        b.append(f'<text x="28" y="{yy}" font-size="14" fill="#8d90c4">{k}</text>'
                 f'<text x="110" y="{yy}" font-size="15" fill="#ffffff">{v}</text>')
    b.append(f'<rect class="cur" x="28" y="{80+5*30-10}" width="10" height="14" fill="#57cc99"/>')
    # right: stat bars
    b.append(pixel_text("STATS", 500, 24, 3, "#ffd166"))
    stats = [("LEETCODE", "Knight · Top 4%", 0.96, "#ffa116"),
             ("CODECHEF", "3 Star  (of 7)", 3/7, "#a0785a"),
             ("CODEFORCES", "Pupil", 0.3, "#57cc99"),
             ("CGPA", "8.70 / 10", 0.87, "#ff5d73")]
    for i, (k, v, pct, color) in enumerate(stats):
        yy = 72 + i * 42
        bw = 420
        b.append(f'<text x="500" y="{yy}" font-size="13" fill="#8d90c4">{k}</text>'
                 f'<text x="{500+bw}" y="{yy}" font-size="13" fill="#ffffff" text-anchor="end">{v}</text>'
                 f'<rect x="500" y="{yy+8}" width="{bw}" height="14" fill="#22254a"/>'
                 f'<rect class="bar" style="animation-delay:{i*0.25}s" x="500" y="{yy+8}" width="{int(bw*pct)//6*6}" height="14" fill="{color}"/>'
                 + "".join(f'<rect x="{500+t}" y="{yy+8}" width="2" height="14" fill="#15172e"/>' for t in range(30, bw, 30)))
    (OUT / "sheet.svg").write_text(svg(W, H, "".join(b), style))

# ---------- footer ----------
def footer():
    W, H = 960, 110
    style = ".blink{animation:blink 1.2s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
    t1, t2 = "GAME SAVED", "CONTINUE THE JOURNEY  >"
    b = [f'<rect width="{W}" height="{H}" fill="#15172e"/>',
         f'<path d="M0 0h{W}v4h-{W}zM0 {H-4}h{W}v4h-{W}zM0 0h4v{H}h-4zM{W-4} 0h4v{H}h-4z" fill="#ffd166"/>',
         pixel_text(t1, (W - text_w(t1, 4)) // 2, 22, 4, "#ffd166"),
         f'<g class="blink">{pixel_text(t2, (W - text_w(t2, 3)) // 2, 70, 3, "#ffffff")}</g>']
    (OUT / "footer.svg").write_text(svg(W, H, "".join(b), style))

hero()
for args in [("lvl-origin", 1, "ORIGIN", "house", "#ffd166"),
             ("lvl-skills", 2, "SKILL FORGE", "gem", "#9b5de5"),
             ("lvl-quests", 3, "QUESTS", "sword", "#4cc9f0"),
             ("lvl-road", 4, "THE ROAD", "sign", "#57cc99"),
             ("lvl-trophy", 5, "TROPHY HALL", "cup", "#ff5d73"),
             ("lvl-save", 0, "SAVE POINT", "save", "#ffd166")]:
    banner(*args)
skills(); sheet(); footer()
print("ok", sorted(p.name for p in OUT.iterdir()))
