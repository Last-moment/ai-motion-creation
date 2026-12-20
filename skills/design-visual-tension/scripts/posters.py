"""Generate editable 800 x 1000 SVG studies. Python 3.9+, standard library only."""
import argparse
from math import cos, sin
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

EN = "Arial, Helvetica, sans-serif"
CN = "Microsoft YaHei, PingFang SC, Noto Sans CJK SC, sans-serif"
SERIF = "SimSun, Songti SC, Noto Serif CJK SC, serif"
INK = "#191e1d"
PAPER = "#f3efe4"


def text(x, y, message, size, color=INK, weight=400, font=EN, spacing=0, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}" '
            f'fill="{color}" {extra}>{escape(message)}</text>')


def rect(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'


def line(x1, y1, x2, y2, c, w=1):
    return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}"/>'


def circle(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'


def path(d, c):
    return f'<path d="{d}" fill="{c}"/>'


def vessel(t, title):
    # Keep the inscription fixed. Lower the very same silhouette toward its foot line.
    y = round(231 + t*146)
    p = [rect(0,0,800,1000,PAPER),
         text(46,61,"东 岸   /   工 艺 馆",19,INK,600,CN),
         text(754,61,"CERAMICS     01—16",18,INK,600,EN,1,"end"),
         line(47,86,753,86,INK,1.6),
         text(43,197,title,104,INK,400,SERIF,9),
         text(757,156,"Still Vessels",43,INK,400,"Georgia, serif",0,"end"),
         text(754,197,"当 代 陶 艺 作 品 展",18,INK,400,CN,1,"end"),
         '<g id="clay" transform="translate(400 %s)">' % y]
    # Cubic profile (radius, y) from lip to foot, filled with contours of thrown clay.
    segments = [((83,0),(80,66),(58,74),(155,111)),
                ((155,111),(270,154),(298,206),(266,300)),
                ((266,300),(244,372),(155,408),(109,445)),
                ((109,445),(101,452),(108,462),(112,468))]
    profile=[]
    for seg in segments:
        for k in range(40):
            a=k/40
            profile.append(tuple(sum(v[i]*f for v,f in zip(seg,[(1-a)**3,3*a*(1-a)**2,3*a*a*(1-a),a**3])) for i in [0,1]))
    profile.append(segments[-1][-1])
    p.append(path("M"+" ".join(f"{x:.2f},{v:.2f}" for x,v in profile+[(-x,v) for x,v in reversed(profile)])+"Z",INK))
    for i in range(1,158,2):
        r,h=profile[i]
        d=0.034*r
        p.append(f'<path d="M{-r:.2f} {h:.2f} Q0 {h+2*d:.2f} {r:.2f} {h:.2f}" fill="none" stroke="#a49d84" stroke-width="{.74+.36*sin(i*.61):.2f}"/>')
    for i in range(32):
        u=0.14+0.026*i
        p.append('<path d="M'+' '.join(f'{-r*cos(u):.2f},{h+0.034*r*sin(u)**2:.2f}' for r,h in profile[1:-2])+'" stroke="#ece2c4" fill="none" opacity=".52" stroke-width=".78"/>')
    p.extend(['<ellipse cx="0" cy="0" rx="83" ry="6" fill="#987452"/>',
              '<ellipse cx="0" cy="0" rx="76" ry="4.3" fill="#0c100f"/>',
              '</g>', circle(667,328,22,"#bd3925"),
              line(47,846,753,846,INK,1.7),
              text(45,920,"04.12 — 06.08",45,INK,400,"Georgia, serif"),
              text(47,960,"东岸工艺馆   一层展厅",18,INK,400,CN,2),
              text(754,918,"泥、火与时间",25,INK,400,SERIF,4,"end"),
              text(754,959,"10:00 – 18:00",20,INK,400,EN,1,"end")])
    return p


def race(t, title):
    # Move both marks to the left and turn the smaller one back. All reading material stays horizontal.
    navy,acid,white = "#122538","#dcff3b","#f5f6ec"
    p=[rect(0,0,800,1000,navy),
       text(44,66,"沿江夜跑计划",22,white,700,CN,3),
       text(757,66,"RIVER RUN   /   07",21,white,700,EN,1,"end"),
       line(45,89,755,89,white,1.4),
       text(33,282,title,192,acid,900,CN,-12),
       text(755,220,"10",146,white,900,EN,-10,"end"),
       text(749,280,"KILOMETRES",20,white,700,EN,5,"end")]
    dx = round(66-208*t)
    p.append(f'<g id="pace" transform="translate({dx} 0)">')
    for i in range(18):
        x = 505-i*39
        w = 38-i*1.92
        y = 572
        dip = 218 - i*2.1
        p.append(path(f'M{x} {y} l{-dip} {-dip} h{-w} l{dip} {dip} l{-dip} {dip} h{w}Z',acid))
    p.append('</g>')
    # Thin resisting chevron, or the same mark running in parallel.
    flip= -1 if t>=.5 else 1
    pos=round(702-206*t)
    p.append(f'<g id="reply" transform="translate({pos} 572) scale({flip} 1)">')
    p.append(path("M0 0 L-106 -106 H-73 L33 0 L-73 106 H-106 Z",white))
    p.append('</g>')
    p.extend([line(45,837,755,837,white,1.4),
              text(43,916,"09.21",70,white,700,EN,-3),
              text(752,912,"20:30",66,acid,700,EN,-3,"end"),
              text(46,959,"江滨公园    东门集合",20,white,500,CN,3),
              text(754,959,"NIGHT SESSION",18,white,700,EN,3,"end")])
    return p
def beat(t, title):
    # One voice exits the repeated row. The schedule stays aligned.
    orange,black,ivory="#ff5729","#181815","#fff0cc"
    p=[rect(0,0,800,1000,orange),
       text(38,84,"OFFBEAT",72,black,900,EN,-5),
       text(755,55,"独立声音现场",23,black,700,CN,3,"end"),
       text(757,83,"LIVE    VOL. 03",17,black,700,EN,2,"end"),
       line(42,109,758,109,black,2),
       text(33,292,title,169,black,900,CN,-10),
       text(758,283,"1/2",154,ivory,800,"Georgia, serif",-8,"end")]
    for i in range(12):
        x=42+i*61
        v=t if i==7 else 0
        y=351+round(v*91)
        p.append(f'<g id="beat-{i+1}" transform="translate({x} {y})">')
        p.append(rect(0,0,45,355,black))
        p.append(f'<ellipse cx="22.5" cy="0" rx="22.5" ry="9.5" fill="{black}"/>')
        p.append(f'<ellipse cx="22.5" cy="355" rx="22.5" ry="9.5" fill="{black}"/>')
        p.append('</g>')
    p.extend([text(40,798,"声音实验室   /   三号仓",22,black,700,CN,1),
              line(42,834,758,834,black,2),
              text(39,942,"11.02",101,black,700,EN,-6),
              text(754,902,"鼓组    ×    合成器",25,black,600,CN,2,"end"),
              text(755,943,"19:30    DOORS OPEN",21,black,700,EN,1,"end")])
    return p


def threshold(t,title):
    # Move the disc across the trim while the door and type stay fixed.
    blue="#1539af"
    ivory="#ffefd6"
    dark="#0d1f57"
    x=round(400+346*t)
    p=[rect(0,0,800,1000,blue),
       text(42,67,"边界剧场",25,ivory,600,CN,6),
       text(755,67,"STAGE     /     04",19,ivory,600,EN,2,"end"),
       line(43,91,757,91,ivory,1.3),
       text(38,239,title,140,ivory,400,SERIF,4),
       text(756,220,"Beyond",63,ivory,400,"Georgia, serif",-3,"end"),
       text(754,259,"独   幕   剧",18,ivory,500,CN,3,"end"),
       f'<g id="light" transform="translate({x} 552)">',
       circle(0,0,260,"#ff8142"),
       '<clipPath id="sun"><circle r="260"/></clipPath>',
       '<g clip-path="url(#sun)">']
    for i in range(48):
        y=-120+i*8
        p.append(rect(-260,y,520,0.45+0.114*i,blue))
    p.extend(['</g>','</g>',
              path('M126 824 L364 630 H427 L589 824 Z',dark),
              rect(364,481,63,149,dark),
              path('M364 481 L406 500 V650 L364 630 Z',ivory),
              circle(397,576,3.6,dark),
              line(43,824,757,824,ivory,1.5),
              text(39,917,"12.12 – 12.15",57,ivory,400,"Georgia, serif",-1),
              text(45,960,"南岸小剧场    黑匣子",18,ivory,500,CN,2),
              text(755,915,"19:45",46,ivory,400,"Georgia, serif",0,"end"),
              text(755,960,"每晚一场",18,ivory,500,CN,3,"end")])
    return p


CASES={"vessel":(vessel,"栖器"),"race":(race,"夜行"),"beat":(beat,"半拍"),"threshold":(threshold,"界外")}


def render(case, t=1, title=None):
    draw,default=CASES[case]
    title=title or default
    if not 0<=t<=1:
        raise ValueError("amount must be in [0, 1]")
    if len(title)!=2 or any(not 0x3400<=ord(ch)<=0x9fff for ch in title):
        raise ValueError("Use two Chinese characters for this sample heading.")
    body=draw(t,title)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="1000" '
            'viewBox="0 0 800 1000" overflow="hidden" role="img" aria-label='+quoteattr(title)+'>\n'
            '<title>'+escape(title)+'</title>\n'+'\n'.join(body)+'\n</svg>\n')


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("case",choices=[*CASES,"all"])
    cli.add_argument("--out",required=True,type=Path,help="Output directory")
    cli.add_argument("--amount",type=float,help="0..1. Omit to export comparison pair.")
    cli.add_argument("--title",help="Two Chinese characters, for a single case")
    args=cli.parse_args()
    if args.title is not None and (args.case=="all" or not args.title):
        cli.error("--title needs a single case and a nonempty title")
    targets={}
    for case in CASES if args.case=="all" else [args.case]:
        for t in ([0,1] if args.amount is None else [args.amount]):
            tag="a" if t==0 else "b" if t==1 else f"{t:g}"
            try:
                targets[args.out/f"{case}-{tag}.svg"]=render(case,t,args.title)
            except ValueError as exc:
                cli.error(str(exc))
    for target in targets:
        if target.exists():
            cli.error(f"File exists. Use a new --out directory: {target}")
    args.out.mkdir(exist_ok=True,parents=True)
    for target,svg in targets.items():
        with target.open("x",encoding="utf-8") as stream:
            stream.write(svg)
        print(target)


if __name__=="__main__":
    main()
