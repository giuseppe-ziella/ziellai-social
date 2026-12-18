# Generatore grafiche social Ziellai (stile del lancio): 1080x1350 post, 1080x1920 reel
import os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "brand")
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
BG = "background: radial-gradient(circle at 15% 8%, #2A2E6A 0%, rgba(42,46,106,0) 45%), radial-gradient(circle at 90% 95%, #0E3A48 0%, rgba(14,58,72,0) 45%), #0B1220"
F = "font-family: 'Inter', sans-serif; color: #F4F6FA"
G = "font-family: 'Inter Display', 'Inter', sans-serif"
PANEL = "background: rgba(17,26,46,0.92); border: 1px solid #1E2A44; border-radius: 24px"
LOGO = f'<img src="file://{B}/logo-negativo.png" style="height: 92px">'


def net(left, top, size=1000, op=0.45, eye=False):
    f = "rete-occhio@2x.png" if eye else "rete-sola@2x.png"
    return f'<img src="file://{B}/{f}" style="position:absolute;left:{left}px;top:{top}px;width:{size}px;opacity:{op}">'


def tag(t, col="#22D3EE"):
    return f'<div style="font-size:26px;font-weight:600;letter-spacing:4px;color:{col};text-transform:uppercase">{t}</div>'


def h(t, sz=84):
    return f'<div style="{G};font-size:{sz}px;line-height:1.04;font-weight:800;letter-spacing:-2px">{t}</div>'


def g(t):
    return f'<span style="background:linear-gradient(90deg,#22D3EE,#818CF8);-webkit-background-clip:text;color:transparent">{t}</span>'


def p(t, sz=34, col="#C4D0E4"):
    return f'<div style="font-size:{sz}px;line-height:1.42;color:{col}">{t}</div>'


def box(t, label="Con Ziellai", col="#22D3EE"):
    return f'''<div style="margin-top:auto;{PANEL};border-color:{col};padding:34px 38px;display:flex;flex-direction:column;gap:12px">
<div style="font-size:22px;font-weight:600;letter-spacing:3px;color:{col};text-transform:uppercase">{label}</div>
<div style="font-size:34px;line-height:1.4">{t}</div></div>'''


PAGES = []


def slide(name, inner, n=None, tot=None, bg_net="", w=1080, hgt=1350, pad="72px 90px 84px"):
    cnt = f'<div style="font-size:26px;color:#B8C0D0;letter-spacing:2px">{n} / {tot}</div>' if n else "<div></div>"
    html = f'''<html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width:{w}px;height:{hgt}px;{BG};position:relative;overflow:hidden;{F}">{bg_net}
<div style="position:absolute;inset:0;box-sizing:border-box;padding:{pad};display:flex;flex-direction:column;gap:38px">
<div style="display:flex;justify-content:space-between;align-items:center">{LOGO}{cnt}</div>
{inner}
</div></div></body></html>'''
    PAGES.append((name, html, w, hgt))


def cta(name, n, tot, title, sub):
    slide(name, f'''<div style="margin-top:auto;display:flex;flex-direction:column;gap:34px">{tag("Demo gratuita")}{h(title, 80)}{p(sub)}
<div style="align-self:flex-start;padding:26px 40px;border-radius:20px;background:linear-gradient(90deg,#22D3EE,#60A5FA);color:#06101F;font-size:34px;font-weight:700">Prenota dal link in bio →</div></div>''',
          n, tot, net(380, -120, 1000, 0.5, True))


def render():
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page()
        for name, html, w, hgt in PAGES:
            pg.set_viewport_size({"width": w, "height": hgt})
            f = f"{OUT}/{name}.html"
            open(f, "w").write(html)
            pg.goto("file://" + f)
            pg.wait_for_timeout(250)
            pg.screenshot(path=f"{OUT}/{name}.jpg", type="jpeg", quality=92)
        b.close()
