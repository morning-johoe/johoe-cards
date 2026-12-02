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
rows = ''.join(f"<div class='row'><span class='s'>{e(c['sector'])}</span><span class='t'>{e(c['title'])}</span></div>" for c in cards)
cover = (f"<div class='logo'>아침조회 · @morning_johoe</div><div class='big'>아침조회</div>"
         f"<div class='date'>{date} 뉴스</div><div class='tag'>사회교사가 말아주는 어제의 뉴스 {len(cards)}개, 출석 부릅니다</div>"
         f"<div class='list'>{rows}</div>")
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
