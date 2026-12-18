from gen import *
import os
S = "file://" + os.path.join(os.path.dirname(os.path.abspath(__file__)), "schermate")


def single(name, kick, title, sub, extra="", sz=100, eye_low=False):
    bg = net(-200, 700, 1300, 0.4, True) if eye_low else net(380, -80, 1000, 0.45, True)
    pos = "margin-top:auto;margin-bottom:auto" if eye_low else "margin-top:auto"
    slide(name, f'''<div style="{pos};display:flex;flex-direction:column;gap:36px">{tag(kick)}{h(title, sz)}{p(sub, 36)}{extra}</div>''', bg_net=bg)


def cover(name, kick, title, sub, n=None, tot=None, sz=92):
    slide(name, f'''<div style="margin-top:auto;display:flex;flex-direction:column;gap:34px">{tag(kick)}{h(title, sz)}{p(sub)}</div>''', n, tot, net(300, -60, 1100, 0.55, True))


def point(name, n, tot, num, title, text, colbox=None):
    inner = f'''<div style="margin-top:auto;margin-bottom:auto;display:flex;flex-direction:column;gap:32px"><div style="{G};font-size:200px;font-weight:800;line-height:.9;color:transparent;-webkit-text-stroke:3px #22D3EE">{num}</div>{h(title, 80)}{p(text, 40)}</div>'''
    if colbox:
        inner += box(colbox)
    slide(name, inner, n, tot, net(420, 700, 900, 0.35))


def shot(name, n, tot, kick, title, text, img, phone=False):
    if phone:
        frame = f'<div style="display:flex;gap:44px;align-items:center;margin-top:auto"><div style="flex:none;width:330px;border-radius:44px;border:12px solid #0c0e14;overflow:hidden;box-shadow:0 0 0 1px rgba(255,255,255,.1),0 30px 80px rgba(0,0,0,.6)"><img src="{S}/{img}" style="display:block;width:100%"></div><div style="display:flex;flex-direction:column;gap:28px">{tag(kick)}{h(title, 66)}{p(text, 32)}</div></div>'
    else:
        frame = f'<div style="display:flex;flex-direction:column;gap:30px;margin-top:auto">{tag(kick)}{h(title, 70)}{p(text, 32)}<div style="border-radius:18px;border:10px solid #10131c;overflow:hidden;box-shadow:0 0 0 1px rgba(255,255,255,.08),0 30px 80px rgba(0,0,0,.6)"><img src="{S}/{img}" style="display:block;width:100%"></div><div style="font-size:21px;color:#7C8AA5">Schermata reale del gestionale Ziellai Ristoranti · dati di esempio</div></div>'
    slide(name, frame, n, tot, net(420, 700, 900, 0.3))


def scene(name, kick, title, sub, eye=False, img=None):
    pic = f'<div style="border-radius:22px;border:10px solid #10131c;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)"><img src="{S}/{img}" style="display:block;width:100%"></div>' if img else ''
    slide(name, f'''<div style="margin-top:auto;margin-bottom:auto;display:flex;flex-direction:column;gap:40px">{tag(kick)}{h(title, 108)}{p(sub, 42)}{pic}</div>''', w=1080, hgt=1920, pad="120px 90px 220px", bg_net=net(-160, 1100, 1400, 0.5, eye))


