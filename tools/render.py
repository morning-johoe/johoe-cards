import json, sys, html
from playwright.sync_api import sync_playwright

data = json.load(open(sys.argv[1]))
out = sys.argv[2]
cards = data['cards']
date = data['date']
pairs = [cards[i:i+2] for i in range(0, len(cards), 2)]
total = 1 + len(pairs)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#fff;font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#1f2a24;word-break:keep-all;overflow-wrap:break-word}
.page{width:1080px;height:1350px;padding:40px 48px 62px;display:flex;flex-direction:column;position:relative}
.foot{position:absolute;left:52px;right:52px;bottom:26px;display:flex;justify-content:space-between;font-size:22px;color:#5b7a68}
.card{border:3px solid #3d7a5a;border-radius:26px;padding:24px 32px 20px;margin-bottom:20px;display:flex;flex-direction:column;flex:1;overflow:hidden}
.sector{display:inline-block;align-self:flex-start;border:2px solid #3d7a5a;color:#2f6a4c;border-radius:999px;padding:4px 18px;font-size:24px;font-weight:700;margin-bottom:12px}
.title{font-size:40px;font-weight:900;line-height:1.25;margin-bottom:10px;color:#17301f}
ul{list-style:none;margin-bottom:10px}
li{font-size:28px;line-height:1.38;padding-left:24px;position:relative;margin-bottom:4px}
li:before{content:'';position:absolute;left:4px;top:17px;width:9px;height:9px;border-radius:50%;background:#3d7a5a}
.why{background:#f3f9f5;border:2px solid #9cc7ad;border-radius:16px;padding:12px 18px;margin-top:auto}
.why b{color:#2f6a4c;font-size:25px;display:block;margin-bottom:2px}
.why .w{font-size:28px;font-weight:700;line-height:1.38}
.why .e{font-size:24px;line-height:1.4;color:#33463b;margin-top:4px}
.src{font-size:21px;color:#6b8577;margin-top:10px;text-align:right}
/* cover */
.hook{font-size:178px;font-weight:900;line-height:1.02;letter-spacing:-6px;color:#111;margin-top:10px;position:relative;z-index:2}
.wm{font-size:40px;color:#b9c4bd;font-weight:700;margin-top:18px}
.burst{position:absolute;right:6px;top:150px;width:540px;height:324px;z-index:3;transform:rotate(-6deg)}
.burst svg{position:absolute;left:0;top:0}
.burst span{position:absolute;left:0;right:0;top:122px;text-align:center;font-size:58px;font-weight:900;color:#d2412b;letter-spacing:-2px}
.mascot{position:absolute;right:40px;bottom:190px;z-index:1}
.cbottom{position:absolute;left:52px;right:52px;bottom:70px;border-top:4px solid #17301f;padding-top:18px}
.csub{font-size:46px;font-weight:900;color:#2f6a4c}
.teaser{font-size:28px;color:#33463b;margin-top:6px}
.brand{font-size:28px;font-weight:700;color:#3d7a5a;letter-spacing:1px}
.brand span{font-weight:400;color:#6b8577;margin-left:8px}
.ctitle{font-size:132px;font-weight:900;line-height:1.08;color:#17301f;margin-top:56px;letter-spacing:-3px}
.bar{width:120px;height:8px;background:#3d7a5a;border-radius:4px;margin:40px 0 46px}
.cloud{display:flex;flex-wrap:wrap;gap:18px 16px;align-content:flex-start}
.kw{display:inline-flex;align-items:center;line-height:1.2;border:3px solid #3d7a5a;border-radius:999px;padding:8px 28px;font-weight:700;color:#1f3d2c;background:#fff;white-space:nowrap}
.kw.k3{background:#eef6f1;color:#17301f;font-weight:900}
.kw.k1{border-width:2px;color:#2f6a4c;font-weight:500}
.csub{margin-top:auto;margin-bottom:24px;font-size:32px;font-weight:700;color:#3d7a5a}
.cover{justify-content:flex-start}
.logo{font-size:30px;font-weight:700;color:#3d7a5a;letter-spacing:2px}
.big{font-size:112px;font-weight:900;color:#17301f;line-height:1.05;margin:18px 0 8px}
.date{font-size:44px;font-weight:700;color:#3d7a5a;margin-bottom:10px}
.tag{font-size:32px;color:#33463b;margin-bottom:30px}
.list{border:3px solid #3d7a5a;border-radius:26px;padding:26px 34px;flex:1}
.row{display:flex;gap:16px;font-size:28px;line-height:1.35;padding:9px 0;border-bottom:1px solid #d7e8de}
.row:last-child{border-bottom:none}
.row .s{flex:0 0 220px;color:#2f6a4c;font-weight:700;font-size:24px;padding-top:3px}
.row .t{flex:1;font-weight:700}
"""

def page(body, n):
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='page{' cover' if n==1 else ''}'>{body}<div class='foot'><span>@morning_johoe · 아침조회</span><span>{n} / {total}</span></div></div></body></html>"

e = html.escape
MASCOT = """<svg width='520' height='560' viewBox='0 0 520 560' xmlns='http://www.w3.org/2000/svg'>
<g stroke='#17301f' stroke-width='7' stroke-linejoin='round' stroke-linecap='round'>
<rect x='40' y='420' width='80' height='110' rx='8' fill='#cfe6d8'/>
<rect x='150' y='360' width='80' height='170' rx='8' fill='#9cc7ad'/>
<rect x='260' y='270' width='80' height='260' rx='8' fill='#5f9e7c'/>
<rect x='370' y='150' width='80' height='380' rx='8' fill='#3d7a5a'/>
<line x1='20' y1='532' x2='500' y2='532'/>
<path d='M60 380 L190 310 L300 225 L430 95' fill='none' stroke='#e0533d' stroke-width='12'/>
<path d='M395 92 L438 88 L432 132' fill='none' stroke='#e0533d' stroke-width='12'/>
</g>
<g transform='translate(118 118)' stroke='#17301f' stroke-width='7' stroke-linecap='round'>
<g fill='none' stroke='#f2b632' stroke-width='10'>
<line x1='0' y1='-118' x2='0' y2='-92'/><line x1='0' y1='92' x2='0' y2='118'/>
<line x1='-118' y1='0' x2='-92' y2='0'/><line x1='92' y1='0' x2='118' y2='0'/>
<line x1='-84' y1='-84' x2='-66' y2='-66'/><line x1='66' y1='-66' x2='84' y2='-84'/>
<line x1='-84' y1='84' x2='-66' y2='66'/><line x1='66' y1='66' x2='84' y2='84'/></g>
<circle r='78' fill='#ffd447'/>
<circle cx='-28' cy='-8' r='20' fill='#fff'/><circle cx='28' cy='-8' r='20' fill='#fff'/>
<line x1='-8' y1='-8' x2='8' y2='-8'/>
<circle cx='-26' cy='-6' r='8' fill='#17301f' stroke='none'/><circle cx='30' cy='-6' r='8' fill='#17301f' stroke='none'/>
<ellipse cx='0' cy='38' rx='26' ry='22' fill='#7a2e1f'/>
<ellipse cx='0' cy='48' rx='14' ry='9' fill='#ff8a8a' stroke='none'/>
<ellipse cx='-52' cy='22' rx='12' ry='7' fill='#ff9f80' stroke='none' opacity='.7'/>
<ellipse cx='52' cy='22' rx='12' ry='7' fill='#ff9f80' stroke='none' opacity='.7'/>
</g></svg>"""
hook=''.join(f"<div>{e(x)}</div>" for x in data['hook'])
cover = (f"<div class='hook'>{hook}</div><div class='wm'>@morning_johoe</div>"
         f"<div class='burst'><svg viewBox='0 0 500 300' width='540' height='324'><polygon points='250,8 292,62 360,22 368,92 470,70 420,140 492,190 400,200 430,282 340,240 300,296 250,240 200,296 160,240 70,282 100,200 8,190 80,140 30,70 132,92 140,22 208,62' fill='#fff' stroke='#17301f' stroke-width='8' stroke-linejoin='round'/></svg><span>{e(data['burst'])}</span></div>"
         f"<div class='mascot'>{MASCOT}</div>"
         f"<div class='cbottom'><div class='csub'>{e(data['cover_sub'])}</div><div class='teaser'>{e(data['teaser'])} →</div></div>")
pages = [page(cover, 1)]
for i, pr in enumerate(pairs):
    body = ''
    for c in pr:
        lis = ''.join(f"<li>{e(s)}</li>" for s in c['summary'])
        ev = ''.join(f"<div class='e'>· {e(x)}</div>" for x in c['evidence'])
        body += (f"<div class='card'><span class='sector'>{e(c['sector'])}</span><div class='title'>{e(c['title'])}</div>"
                 f"<ul>{lis}</ul><div class='why'><b>왜 중요한가</b><div class='w'>{e(c['why'])}</div>{ev}</div>"
                 f"<div class='src'>출처: {e(c['source'])}</div></div>")
    if len(pr) == 1:
        body += "<div style='flex:1'></div>"
    pages.append(page(body, i + 2))

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    bad = []
    for i, h in enumerate(pages, 1):
        pg.set_content(h)
        pg.wait_for_timeout(200)
        over = pg.evaluate("Array.from(document.querySelectorAll('.card,.list')).map(x=>x.scrollHeight-x.clientHeight)")
        if any(o > 1 for o in over):
            bad.append((i, over))
        pg.screenshot(path=f"{out}/{i:02d}.jpg", type='jpeg', quality=90)
    b.close()
print('overflow:', bad)
