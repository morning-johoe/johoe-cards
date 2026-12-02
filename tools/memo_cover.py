import sys, json, pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path('/home/claude/cards')
FONT = D / 'fonts/node_modules/@fontsource/gaegu'

TEACH={'fox':('정치쌤',''),'husky':('법과사회쌤',''),'squirrel':('사회와문화쌤',''),'bordercollie':('경제쌤','')}
def cover_html(c):
    base=''.join(ch for ch in c['char'] if not ch.isdigit()); subj,nm=TEACH[base]
    tease = ' · '.join(f"<span style='white-space:nowrap'>{t}</span>" for t in c['teaser'])
    return f"""<html><head><meta charset='utf-8'>
<link rel='stylesheet' href='file://{FONT}/korean-400.css'>
<link rel='stylesheet' href='file://{FONT}/korean-700.css'>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:'Gaegu',sans-serif;letter-spacing:-3px;word-break:keep-all;
 background:#e9e1d6;background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.18) 0 2px,transparent 2px 6px)}}
.paper{{position:absolute;left:70px;top:90px;width:940px;height:1170px;background:#fbf8f1;background-image:repeating-linear-gradient(0deg,transparent 0 63px,rgba(120,150,130,.13) 63px 65px);transform:rotate(-1.2deg);
 box-shadow:0 14px 30px rgba(80,60,40,.18),0 2px 4px rgba(80,60,40,.12)}}
.tape{{position:absolute;left:380px;top:58px;width:320px;height:74px;transform:rotate(-3deg);opacity:.85;
 background:rgba(214,203,180,.85)}}
.in{{position:absolute;inset:0;padding:110px 80px 0;transform:rotate(-1.2deg);transform-origin:540px 675px;left:70px;top:90px;width:940px;height:1170px}}
.date{{font-family:'Noto Sans CJK KR';letter-spacing:0;font-size:38px;color:#2f6a4c;font-weight:700;border-bottom:3px solid #2f6a4c;display:inline-block;padding-bottom:6px}}
.h1{{font-family:'Noto Sans CJK KR';font-weight:900;letter-spacing:-6px;font-size:150px;color:#1f2420;line-height:1.05;margin-top:40px;position:relative;display:inline-block}}
.hl{{position:absolute;left:-10px;right:-14px;bottom:18px;height:46px;background:#f0d98a;opacity:.85;z-index:-1;border-radius:6px;transform:rotate(-1deg)}}
.h2{{font-family:'Noto Sans CJK KR';letter-spacing:-2px;font-size:62px;font-weight:700;color:#3a3f3a;margin-top:20px}}
.circ{{position:relative;display:inline-block;margin-top:36px;padding:10px 46px;font-size:118px;font-weight:700;color:#c8423a}}
.circ svg{{position:absolute;left:-30px;top:-22px;width:calc(100% + 60px);height:calc(100% + 44px)}}
.note{{font-family:'Noto Sans CJK KR';letter-spacing:-1px;font-size:38px;color:#2a2f2a;margin-top:46px;font-weight:700}}
.tease{{font-family:'Noto Sans CJK KR';letter-spacing:-1px;font-size:30px;color:#5b6a60;margin-top:14px;width:560px;line-height:1.5}}
.leaf{{position:absolute;left:96px;bottom:80px;font-size:40px;color:#8aa77c}}
.char{{position:absolute;right:46px;bottom:20px;height:{c.get('char_h',640)}px;filter:drop-shadow(0 10px 12px rgba(60,40,20,.18))}}
.handle{{position:absolute;left:120px;bottom:118px;font-family:'Noto Sans CJK KR';letter-spacing:0;font-size:28px;color:#7d867f;font-weight:700}}
.tag{{position:absolute;right:60px;bottom:{c.get('char_h',640)+40}px;background:#fff;border:4px solid #2f6a4c;border-radius:14px;padding:10px 22px 12px;transform:rotate(3deg);box-shadow:4px 5px 0 rgba(47,106,76,.25);text-align:center;font-family:'Noto Sans CJK KR';letter-spacing:-1px}}
.tag:before{{content:'';position:absolute;left:50%;top:-26px;width:4px;height:24px;background:#2f6a4c}}
.tag .s{{font-size:20px;color:#5b7a68;font-weight:700}} .tag .b{{font-size:38px;color:#1f3d2c;font-weight:900;line-height:1.15}} .tag .n{{font-size:22px;color:#2f6a4c;font-weight:700}}
</style></head><body>
<div class='paper'></div><div class='tape'></div>
<div class='in'>
 <div class='date'>{c['date_line']}</div>
 <div class='h1'><span class='hl'></span>{c['title']}</div>
 <div class='h2'>{c['sub']}</div>
 <div class='circ'><svg viewBox='0 0 400 160' preserveAspectRatio='none'><path d='M30 90 C20 30 120 12 210 14 C310 16 392 40 386 86 C380 138 280 150 190 148 C100 146 18 130 22 84 C24 60 60 40 96 34' fill='none' stroke='#c8423a' stroke-width='5' stroke-linecap='round'/></svg>{c['circle']}</div>
 <div class='note'>{c['note']}</div>
 <div class='tease'>{tease}</div>
</div>
<div class='handle'>@morning_johoe</div>
<div class='tag'><div class='s'>오늘의 조회</div><div class='b'>{subj}</div></div>
<img class='char' src='file://{D}/chars/{c['char']}.png'>
</body></html>"""

def render(c, out):
    p = D / 'tmp_cover.html'; p.write_text(cover_html(c))
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        pg.goto(f'file://{p}'); pg.wait_for_timeout(600)
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=out, type='jpeg', quality=92); b.close()

if __name__ == '__main__':
    c = json.load(open(sys.argv[1]))
    render(c, sys.argv[2])
