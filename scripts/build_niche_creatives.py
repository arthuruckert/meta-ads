"""Write 1080x1350 native-style ad creatives (HTML) per niche, then render them to PNG with render_creatives.js.
Run: python3 scripts/build_niche_creatives.py <tmp-html-dir> && node scripts/render_creatives.js <tmp-html-dir>"""
import html
import sys
from pathlib import Path

from niches import NICHES, PLAN_FULL, PLAN_META, PRICE_FULL, PRICE_META

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]).resolve()
FACE = (ROOT / "assets" / "arthur.jpg").as_uri()
e = html.escape

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:"Inter","Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.hi{color:#3fe0ff}
%s
</style></head><body>%s</body></html>"""


def plain(n):
    css = """body{background:#0b0f19;color:#eef2ff;padding:110px 90px;display:flex;flex-direction:column;justify-content:center;position:relative}
.eb{font-size:26px;letter-spacing:.14em;color:#8d97b4;font-weight:600;margin-bottom:40px}
h1{font-family:"Inter Display","Inter",sans-serif;font-size:96px;line-height:1.02;font-weight:800;letter-spacing:-.035em}
p{font-size:36px;line-height:1.4;color:#c4cbe0;margin-top:46px;max-width:860px}
.tag{display:inline-flex;gap:18px;align-items:baseline;margin-top:60px;border:2px solid #3fe0ff;border-radius:18px;padding:22px 30px;align-self:flex-start}
.tag b{font-size:64px;font-weight:800;letter-spacing:-.03em}.tag span{font-size:28px;color:#8d97b4}
.h{position:absolute;left:90px;bottom:70px;font-size:24px;color:#8d97b4}"""
    body = f"""<div class="eb">{e(n['cr_eyebrow'])}</div><h1>{n['cr_plain_h']}</h1><p>{e(n['cr_plain_p'])}</p>
<div class="tag"><b>${PRICE_META}</b><span>/ month · Meta ads only</span></div><div class="h">@arthuruckert</div>"""
    return BASE % (css, body)


def imessage(n):
    css = """body{background:#fff;color:#000;display:flex;flex-direction:column}
.top{background:#f6f6f8;border-bottom:1px solid #ddd;padding:40px 0 26px;text-align:center;position:relative}
.top img{width:110px;height:110px;border-radius:50%;object-fit:cover}
.top div{font-size:28px;margin-top:10px;font-weight:500}
.back{position:absolute;left:40px;top:80px;color:#0a84ff;font-size:56px}
.time{text-align:center;color:#8e8e93;font-size:24px;margin:34px 0 18px}
.msgs{flex:1;padding:0 40px;display:flex;flex-direction:column;gap:20px}
.m{max-width:760px;font-size:35px;line-height:1.32;padding:24px 32px;border-radius:44px}
.me{align-self:flex-end;background:#0a84ff;color:#fff}
.them{align-self:flex-start;background:#e9e9eb;color:#000}
.del{align-self:flex-end;color:#8e8e93;font-size:22px;margin-top:-8px}
.bar{display:flex;gap:20px;align-items:center;padding:24px 40px 44px}
.plus{width:64px;height:64px;border-radius:50%;background:#e9e9eb;display:grid;place-items:center;font-size:40px;color:#8e8e93}
.in{flex:1;border:2px solid #ddd;border-radius:40px;padding:16px 28px;font-size:30px;color:#b0b0b5}"""
    msgs = "".join(f'<div class="m {who}">{e(t)}</div>' for who, t in n["cr_im"])
    body = f"""<div class="top"><span class="back">&#8249;</span><img src="{FACE}"><div>{e(n['cr_im_contact'])} &#8250;</div></div>
<div class="time">Today 9:14 AM</div><div class="msgs">{msgs}<div class="del">Read</div></div>
<div class="bar"><div class="plus">+</div><div class="in">iMessage</div></div>"""
    return BASE % (css, body)


def plans(n):
    css = """body{background:#0b0f19;color:#eef2ff;padding:90px 70px;display:flex;flex-direction:column}
.eb{font-size:24px;letter-spacing:.14em;color:#8d97b4;font-weight:600}
h1{font-family:"Inter Display","Inter",sans-serif;font-size:84px;line-height:1.04;font-weight:800;letter-spacing:-.03em;margin:26px 0 50px;max-width:900px}
.g{display:grid;grid-template-columns:1fr 1fr;gap:28px;flex:1}
.c{border:2px solid #2a3350;border-radius:28px;padding:40px 36px;display:flex;flex-direction:column;gap:22px;background:#10162a}
.c.top{border-color:#3fe0ff}
.c h2{font-size:38px;font-weight:700}
.p{font-size:84px;font-weight:800;letter-spacing:-.04em;line-height:1}.p span{font-size:28px;color:#8d97b4;font-weight:500;letter-spacing:0}
ul{list-style:none;display:grid;gap:26px}li{font-size:32px;line-height:1.3;color:#c4cbe0;padding-left:38px;position:relative}
li:before{content:"\\2713";position:absolute;left:0;color:#7bffc9;font-weight:700}
.f{margin-top:40px;font-size:28px;color:#8d97b4}"""
    meta = "".join(f"<li>{e(t)}</li>" for t in PLAN_META)
    full = "".join(f"<li>{e(t)}</li>" for t in PLAN_FULL)
    body = f"""<div class="eb">{e(n['cr_eyebrow'])}</div><h1>Two plans. <span class="hi">No mystery fees.</span></h1>
<div class="g"><div class="c"><h2>Meta Only</h2><div class="p">${PRICE_META}<span> / mo</span></div><ul>{meta}</ul></div>
<div class="c top"><h2>Complete</h2><div class="p">${PRICE_FULL:,}<span> / mo</span></div><ul>{full}</ul></div></div>
<div class="f">Ad spend not included. You pay Meta directly and set the budget. &nbsp;@arthuruckert</div>"""
    return BASE % (css, body)


def ig(n):
    css = """body{background:#fff;color:#000;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:20px;padding:26px 30px}
.hd img{width:76px;height:76px;border-radius:50%;object-fit:cover}
.hd b{font-size:28px;display:block}.hd span{font-size:22px;color:#555}.dots{margin-left:auto;font-size:40px;letter-spacing:4px}
.post{background:#0b0f19;color:#eef2ff;height:900px;padding:80px 70px;display:flex;flex-direction:column;position:relative}
.post h1{font-family:"Inter Display","Inter",sans-serif;font-size:78px;line-height:1.05;font-weight:800;letter-spacing:-.03em;margin-bottom:46px}
.row{display:flex;gap:28px;font-size:40px;line-height:1.25;font-weight:600;margin-bottom:30px}.row i{font-style:normal;color:#8d97b4;width:60px;flex:none}
.wm{position:absolute;right:40px;bottom:30px;font-size:22px;color:#8d97b4}
.ic{display:flex;gap:34px;padding:26px 30px 10px;font-size:46px}.ic span:last-child{margin-left:auto}
.cap{padding:6px 30px;font-size:26px;line-height:1.4}.cap b{margin-right:8px}
.ago{padding:10px 30px;font-size:20px;color:#8e8e93}"""
    rows = "".join(f'<div class="row"><i>0{i + 1}</i><span>{e(t)}</span></div>' for i, t in enumerate(n["cr_ig_list"]))
    body = f"""<div class="hd"><img src="{FACE}"><div><b>arthuruckert</b><span>Meta Ads · {e(n['who'])}</span></div><div class="dots">&middot;&middot;&middot;</div></div>
<div class="post"><h1>{n['cr_ig_h']}</h1>{rows}<div class="wm">@arthuruckert</div></div>
<div class="ic"><span>&#9825;</span><span>&#9711;</span><span>&#10148;</span><span>&#9744;</span></div>
<div class="cap"><b>arthuruckert</b>{e(n['cr_ig_cap'])}</div><div class="ago">1 DAY AGO</div>"""
    return BASE % (css, body)


if __name__ == "__main__":
    for n in NICHES:
        d = OUT / n["slug"]
        d.mkdir(parents=True, exist_ok=True)
        for name, fn in (("01-plain-agency-cost", plain), ("02-im-pricing-chat", imessage), ("03-sheet-two-plans", plans), ("04-ig-3-signs", ig)):
            text = fn(n)
            assert "—" not in text
            (d / f"{name}.html").write_text(text, encoding="utf-8")
    print("html in", OUT)
