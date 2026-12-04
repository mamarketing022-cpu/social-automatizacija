import sys
cmd = sys.argv[1]
sys.argv = ["gen", "x"]
from gen import render

FADE_B = '<div class=a style="inset:0;background:linear-gradient(180deg,rgba(8,7,6,.5) 0%,rgba(8,7,6,0) 16%,rgba(8,7,6,0) 58%,rgba(8,7,6,.94) 80%,rgba(8,7,6,1) 100%)"></div>'
FADE_T = '<div class=a style="inset:0;background:linear-gradient(180deg,rgba(8,7,6,.94) 0%,rgba(8,7,6,.76) 26%,rgba(8,7,6,0) 46%,rgba(8,7,6,0) 88%,rgba(8,7,6,.45) 100%)"></div>'
LOGO = '<div class=logo style="left:44px;top:36px;width:190px;height:84px;background-position:left"></div>'
CIJENA = 'display:inline-block;border:1.5px solid #d8b26c;border-radius:40px;padding:8px 26px;font-family:Manrope,sans-serif;font-weight:600;font-size:34px;color:#f3dca4;letter-spacing:.04em'
INFO = ["Prekinute mladosti 8, Tuzla", "Certifikat uz svaki komad", "Dostava u cijeloj BiH · pouzećem"]


def slajd(name, img, n, uk, naslov, opis, cijena, gore=False, pos="center"):
    pill = f'<div style="{CIJENA}">{cijena}</div>' if cijena else ""
    blok = f'''<div class="serif it"><span class=gold style="font-size:100px">{naslov}</span></div>
      <div class=hair style="margin:22px 0 18px"></div>
      <div class=sans style="font-size:23px;margin-bottom:22px">{opis}</div>
      {pill}'''
    mjesto = "top:140px" if gore else "bottom:60px"
    render(name, f'''<div class=ph style="background-image:url({img});background-position:{pos}"></div>{FADE_T if gore else FADE_B}{LOGO}
    <div class="a sans" style="right:48px;top:64px;font-size:20px">{n} / {uk}</div>
    <div class=a style="left:64px;right:64px;{mjesto}">{blok}</div>''')


def kolaz(name, slike, naslov, pod):
    w = 1080 // len(slike)
    panels = "".join(f'<div class=a style="left:{i*w}px;top:0;width:{w}px;height:1350px;background:url({s}) {p}/cover;border-right:2px solid #0b0a09"></div>' for i, (s, p) in enumerate(slike))
    render(name, f'''{panels}<div class=a style="inset:0;background:linear-gradient(180deg,rgba(8,7,6,.94) 0%,rgba(8,7,6,.78) 28%,rgba(8,7,6,0) 48%,rgba(8,7,6,0) 82%,rgba(8,7,6,.82) 100%)"></div>
    <div class=logo style="left:0;right:0;top:36px;height:120px"></div>
    <div class="a serif it" style="left:0;right:0;top:185px;text-align:center"><span class=gold style="font-size:{130 if len(naslov) < 16 else 108}px">{naslov}</span></div>
    <div class="a sans" style="left:0;right:0;top:370px;text-align:center;font-size:25px">{pod}</div>
    <div class="a sans" style="left:0;right:0;bottom:44px;text-align:center;font-size:22px;color:#f3dca4">Listajte →</div>''')


def cta(name, naslov, linije, poruka):
    li = "<br>".join(linije)
    render(name, f'''<div class=a style="inset:0;background:radial-gradient(ellipse at 50% 35%,#2a1f12,#0b0a09 70%)"></div>
    <div class=logo style="left:190px;right:190px;top:130px;height:300px"></div>
    <div class="a serif it" style="left:0;right:0;top:500px;text-align:center"><span class=gold style="font-size:92px">{naslov}</span></div>
    <div class=a style="left:110px;right:110px;top:650px;text-align:center"><div class=body style="font-size:35px">{poruka}</div></div>
    <div class=a style="left:0;right:0;top:880px;text-align:center"><div class=sans style="font-size:25px;line-height:2.1">{li}</div></div>
    <div class="a serif it" style="left:0;right:0;bottom:70px;text-align:center"><span class=gold style="font-size:44px">emazlatoisrebro.com</span></div>''')


if cmd == "pon":
    kolaz("b1", [("y_tirk.jpg", "45% 60%"), ("y_nplavi.jpg", "55% 40%"), ("y_lplava.jpg", "55% 55%"), ("y_lkamen.jpg", "60% 60%")],
          "Rođene u decembru", "Nijanse plave za zimske rođendane · Tuzla")
    slajd("b2", "y_tirk.jpg", 1, 4, "Tirkizna djetelina", "Srebrna narukvica s pozlatom", "26 KM", False, "center 40%")
    slajd("b3", "y_nplavi.jpg", 2, 4, "Plavi kamenovi", "Srebrna narukvica", "84 KM", False, "center 35%")
    slajd("b4", "y_lplava.jpg", 3, 4, "Plava djetelina", "Srebrni lančić", "", False, "center 30%")
    slajd("b5", "y_lkamen.jpg", 4, 4, "Plavi kamen", "Srebrni lančić", "", False, "center 35%")
    cta("b6", "Ko slavi u decembru?", INFO, "Označite slavljenicu u komentaru. Cijene lančića: pitajte nas u poruci.")
if cmd == "pet":
    kolaz("s1", [("y_cvjet.jpg", "40% 60%"), ("y_ovalne.jpg", "65% 55%"), ("y_zvjezd.jpg", "55% 40%"), ("y_ljub.jpg", "50% 55%")],
          "Narukvice koje sjaje", "Srebrne narukvice s cirkonima · Tuzla")
    slajd("s2", "y_cvjet.jpg", 1, 4, "Cirkonski cvjetovi", "Srebrna narukvica", "120 KM", True, "center bottom")
    slajd("s3", "y_ovalne.jpg", 2, 4, "Ovalne karike", "Srebrna narukvica · cirkoni", "101 KM", True, "center bottom")
    slajd("s4", "y_zvjezd.jpg", 3, 4, "Zvjezdice", "Srebrna narukvica", "33 KM", True, "center bottom")
    slajd("s5", "y_ljub.jpg", 4, 4, "Ljubičasti kamenovi", "Srebrna narukvica", "141 KM", True, "center bottom")
    cta("s6", "Koja je vaša?", INFO, "Napišite 1, 2, 3 ili 4 u komentar, ili sačuvajte za poklon.")
