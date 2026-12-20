"""assets/*.svg зургуудыг үүсгэнэ: python make.py"""
from html import escape as e
from pathlib import Path
W = 840
CSS = """
text{font-family:ui-monospace,'Cascadia Mono',Consolas,Menlo,'DejaVu Sans Mono',monospace;font-size:15px;fill:#c9d1d9;white-space:pre}
.p{fill:#7ee787}.k{fill:#79c0ff}.d{fill:#8b949e}.y{fill:#f2cc60}
.type{animation:type .7s steps(24) both}.in{animation:in .25s both}
.cur{animation:blink 1.1s steps(1) infinite}
.bob{animation:bob 1.6s steps(2) infinite}
@keyframes type{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes in{from{opacity:0}}
@keyframes blink{50%{opacity:0}}
@keyframes bob{50%{transform:translateY(-8px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""
def frame(h, title, label, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{e(label)}">
<style>{CSS}</style>
<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="10" fill="#0d1117" stroke="#30363d"/>
<path d="M.5 36V10.5a10 10 0 0 1 10-10h{W-21}a10 10 0 0 1 10 10V36z" fill="#161b22" stroke="#30363d"/>
<circle cx="20" cy="18" r="6" fill="#ff5f56"/><circle cx="40" cy="18" r="6" fill="#ffbd2e"/><circle cx="60" cy="18" r="6" fill="#27c93f"/>
<text x="{W/2}" y="23" text-anchor="middle" class="d" style="font-size:13px">{e(title)}</text>
{body}
</svg>
'''
def cmd(y, t, c):
    return f'<text x="24" y="{y}" class="in" style="animation-delay:{max(t-.2,0):.1f}s"><tspan class="p">taazaa@ub</tspan><tspan class="d">:~$ </tspan></text><text x="150" y="{y}" class="type" style="animation-delay:{t}s">{e(c)}</text>'
def line(x, y, t, s, c=""):
    return f'<text x="{x}" y="{y}" class="in {c}" style="animation-delay:{t}s">{s}</text>'

INV = ["..#.....#..","...#...#...","..#######..",".##.###.##.","###########","#.#######.#","#.#.....#.#","...##.##..."]
inv = "".join(f'<rect x="{40+c*14}" y="{112+r*14}" width="14.5" height="14.5"/>' for r, row in enumerate(INV) for c, ch in enumerate(row) if ch == "#")
info = [("Нэр","Taazaa"),("Сургууль","MUST-SICT"),("Байршил","Улаанбаатар"),("Сурч байгаа","AI, Python, web"),("Сонирхол","тоглоом, шинэ технологи"),("Вэб","playmax.mn")]
b = cmd(66, .2, "neofetch") + f'<g class="in" style="animation-delay:1s"><g class="bob" fill="#7ee787">{inv}</g></g>'
for i,(k,v) in enumerate(info):
    b += line(240, 112+i*24, 1.1+i*.12, f'<tspan class="k">{e(k)}</tspan>') + line(380, 112+i*24, 1.1+i*.12, e(v))
b += "".join(f'<rect class="in" style="animation-delay:1.9s" x="{240+i*26}" y="244" width="26" height="14" fill="{c}"/>' for i,c in enumerate(["#ff7b72","#f2cc60","#7ee787","#79c0ff","#d2a8ff","#c9d1d9"]))
b += cmd(296, 2.2, "sudo make coffee")
b += line(24, 320, 3, "Кофе дууслаа. Оронд нь код бичье.", "y")
b += f'<g class="in" style="animation-delay:3.4s"><text x="24" y="356"><tspan class="p">taazaa@ub</tspan><tspan class="d">:~$ </tspan></text><rect class="cur" x="150" y="343" width="9" height="17" fill="#c9d1d9"/></g>'
Path("assets/terminal.svg").write_text(frame(380,"taazaa@ub: ~","Taazaa, MUST-SICT-ийн оюутан, Улаанбаатар. AI, Python, web сурч байна.",b), encoding="utf-8")

c = cmd(66,.2,"cat nogoon-baritsaa.txt")
c += line(24,100,1,"Ногоон барьцаа","p")
for i,s in enumerate(["Уурхайн нөхөн сэргээлтийн барьцааг ухаалаг гэрээнд түгжинэ.","Газар үнэхээр сэргэсэн нь нотлогдвол мөнгө компанид буцна.","Үгүй бол орон нутгийн санд шилжинэ."]):
    c += line(24,126+i*24,1.15+i*.12,e(s))
c += line(24,212,1.6,'<tspan class="k">stack</tspan>  Solidity, Django, JavaScript')
Path("assets/nogoon.svg").write_text(frame(236,"~/projects/nogoon-baritsaa","Ногоон барьцаа: уурхайн нөхөн сэргээлтийн барьцааны ухаалаг гэрээ",c), encoding="utf-8")
