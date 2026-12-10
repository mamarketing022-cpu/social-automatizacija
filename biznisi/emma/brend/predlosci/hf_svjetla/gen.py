# Generise HyperFrames kompoziciju: reels "Upalite svjetla" (Emma's Jewelry, 16.12.2026)
import json, pathlib
P = pathlib.Path(__file__).parent
W, H = 1080, 1920

ITEMS = [  # id, slika, naziv (2 reda), cijena, broj
    ("r1", "pr_trostruki_v.jpg", "Prsten trostruki V<br>sa cirkonima", "62 KM", "01"),
    ("r2", "pr_zmija.jpg", "Prsten zmija<br>sa cirkonima", "30 KM", "02"),
    ("r3", "pr_ukrsteni_pave.jpg", "Ukršteni prsten<br>sa pavé cirkonima", "45 KM", "03"),
    ("r4", "set_visece_baget_zl.jpg", "Set minđuše i lančić<br>s baget cirkonom", "113 KM", "04"),
]
HOOK = 2.6
SLOT = [3.0, 3.0, 3.0, 3.4]
END = 4.3
starts = []
t = HOOK
for s in SLOT:
    starts.append(round(t, 2)); t += s
END_START = round(t, 2)
TOTAL = round(END_START + END, 2)

BASE_CSS = """
  #root{position:absolute;inset:0;overflow:hidden;background:radial-gradient(90% 60% at 50% 38%,#2b0a13 0%,#0a0706 72%);font-family:'Montserrat',sans-serif;color:#f6ecd9}
  .gold{background:linear-gradient(100deg,#f8e6b6,#d1a85e 42%,#f3dca4 68%,#a9803f);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 .09em}
"""
STAR = '<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="#fff6dc"/></svg>'

def reveal(cid, img, name, price, num, dur):
    stars = [(0.30, 0.30, 70), (0.68, 0.42, 54), (0.44, 0.62, 46), (0.74, 0.20, 36)]
    star_html = "".join(
        f'<div id="{cid}-s{i}" class="star" style="left:{int(160+760*x)-sz//2}px;top:{int(200+800*y)-sz//2}px;width:{sz}px;height:{sz}px">{STAR}</div>'
        for i, (x, y, sz) in enumerate(stars))
    star_tw = "".join(
        f'tl.fromTo("#{cid}-s{i}",{{scale:0,rotation:-30,opacity:0}},{{scale:1,rotation:20,opacity:1,duration:0.28,ease:"power2.out"}},{0.62+i*0.16:.2f});'
        f'tl.to("#{cid}-s{i}",{{scale:0,rotation:70,opacity:0,duration:0.4,ease:"power2.in"}},{0.92+i*0.16:.2f});'
        for i in range(len(stars)))
    return f"""<template>
<style>{BASE_CSS}
  #{cid}-ph{{position:absolute;left:160px;top:200px;width:760px;height:950px;overflow:hidden;
    -webkit-mask-image:radial-gradient(62% 58% at 50% 48%,#000 58%,transparent 100%);mask-image:radial-gradient(62% 58% at 50% 48%,#000 58%,transparent 100%)}}
  #{cid}-img{{width:100%;height:100%;object-fit:cover}}
  #{cid}-dark{{position:absolute;inset:0;background:#070404}}
  #{cid}-sweep{{position:absolute;top:-10%;left:0;width:45%;height:120%;mix-blend-mode:screen;
    background:radial-gradient(closest-side,rgba(255,240,210,.5),rgba(255,240,210,.18) 55%,rgba(255,240,210,0) 100%);transform-origin:50% 50%}}
  #{cid}-flash{{position:absolute;inset:0;background:radial-gradient(55% 40% at 50% 42%,rgba(255,236,200,.75),rgba(255,236,200,0) 70%);mix-blend-mode:screen;opacity:0}}
  .star{{position:absolute;filter:drop-shadow(0 0 10px rgba(255,235,190,.9))}}
  #{cid}-num{{position:absolute;left:110px;top:300px;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:64px}}
  #{cid}-cap{{position:absolute;left:110px;right:150px;top:1165px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px}}
  #{cid}-name{{font-family:'Playfair Display',serif;font-weight:700;font-size:46px;line-height:1.15;text-shadow:0 4px 20px rgba(0,0,0,.8)}}
  #{cid}-price{{flex:none;font-weight:800;font-size:58px;color:#120b08;background:linear-gradient(100deg,#f8e6b6,#d1a85e 50%,#f3dca4);padding:14px 34px;border-radius:999px}}
</style>
<div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
  <div id="{cid}-ph"><img id="{cid}-img" src="assets/img/{img}"><div id="{cid}-dark"></div><div id="{cid}-sweep"></div><div id="{cid}-flash"></div></div>
  <div id="{cid}-stars" data-layout-ignore>{star_html}</div>
  <div id="{cid}-num"><span class="gold">{num}</span></div>
  <div id="{cid}-cap"><div id="{cid}-name">{name}</div><div id="{cid}-price">{price}</div></div>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#{cid}-img",{{scale:1.0}},{{scale:1.07,duration:{dur},ease:"none"}},0);
  tl.fromTo("#{cid}-dark",{{opacity:0.9}},{{opacity:0,duration:0.35,ease:"power2.out"}},0.15);
  tl.fromTo("#{cid}-flash",{{opacity:0}},{{opacity:1,duration:0.12,ease:"power1.out"}},0.15);
  tl.to("#{cid}-flash",{{opacity:0,duration:0.6,ease:"power2.out"}},0.3);
  tl.fromTo("#{cid}-sweep",{{xPercent:-130}},{{xPercent:260,duration:1.0,ease:"power2.inOut"}},0.45);
  {star_tw}
  tl.fromTo("#{cid}-num",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},0.5);
  tl.fromTo("#{cid}-name",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},0.7);
  tl.fromTo("#{cid}-price",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.45,ease:"back.out(2)"}},0.95);
  window.__timelines["{cid}"] = tl;
</script>
</template>
"""

hook = f"""<template>
<style>{BASE_CSS}
  #hook-bg{{position:absolute;left:80px;top:430px;width:920px;height:1150px;object-fit:cover;opacity:.22;
    -webkit-mask-image:radial-gradient(55% 50% at 50% 50%,#000 40%,transparent 100%);mask-image:radial-gradient(55% 50% at 50% 50%,#000 40%,transparent 100%)}}
  #hook-kick{{position:absolute;left:90px;right:90px;top:420px;text-align:center;font-weight:800;font-size:32px;letter-spacing:.3em;color:#d8b26c}}
  #hook-title{{position:absolute;left:60px;right:60px;top:500px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:150px;line-height:1.02}}
  #hook-sub{{position:absolute;left:90px;right:90px;top:900px;text-align:center;font-size:44px;font-weight:600;line-height:1.35}}
  #hook-flash{{position:absolute;inset:0;background:#fff3dc;opacity:0}}
</style>
<div id="root" data-composition-id="hook" data-width="{W}" data-height="{H}">
  <img id="hook-bg" src="assets/img/set_visece_baget_zl.jpg">
  <div id="hook-kick">NOVOGODIŠNJA NOĆ</div>
  <div id="hook-title"><span class="gold">Upalite<br>svjetla.</span></div>
  <div id="hook-sub">4 komada koja sjaje ✨</div>
  <div id="hook-flash"></div>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#hook-title",{{scale:1.0}},{{scale:1.05,duration:{HOOK},ease:"none"}},0);
  tl.fromTo("#hook-sub",{{opacity:0.75,y:12}},{{opacity:1,y:0,duration:0.8,ease:"power3.out"}},0);
  tl.fromTo("#hook-bg",{{opacity:0.1}},{{opacity:0.3,duration:2,ease:"sine.inOut"}},0);
  tl.fromTo("#hook-flash",{{opacity:0}},{{opacity:0.9,duration:0.25,ease:"power2.in"}},{HOOK-0.3:.2f});
  window.__timelines["hook"] = tl;
</script>
</template>
"""

end = f"""<template>
<style>{BASE_CSS}
  #end-logo{{position:absolute;left:290px;top:300px;width:500px}}
  #end-title{{position:absolute;left:60px;right:60px;top:560px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:96px;line-height:1.06}}
  #end-q{{position:absolute;left:90px;right:90px;top:820px;text-align:center;font-size:42px;font-weight:600}}
  #end-info{{position:absolute;left:90px;right:90px;top:960px;padding-top:36px;border-top:2px solid rgba(216,178,108,.5);text-align:center;font-size:38px;line-height:1.7;font-weight:500}}
  #end-info b{{color:#f8e6b6}}
  #end-flash{{position:absolute;inset:0;background:#fff3dc;opacity:0}}
</style>
<div id="root" data-composition-id="end" data-width="{W}" data-height="{H}">
  <img id="end-logo" src="assets/img/logo.png">
  <div id="end-title"><span class="gold">Koji je vaš<br>za tu noć?</span></div>
  <div id="end-q">Napišite broj u komentar 👇</div>
  <div id="end-info"><b>Prekinute mladosti 8, Tuzla</b><br>Dostava u cijeloj BiH · pouzećem<br>Certifikat uz svaki komad</div>
  <div id="end-flash"></div>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#end-flash",{{opacity:0}},{{opacity:0.7,duration:0.08}},0);tl.to("#end-flash",{{opacity:0,duration:0.5,ease:"power2.out"}},0.08);
  tl.fromTo("#end-logo",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},0.1);
  tl.fromTo("#end-title",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},0.3);
  tl.fromTo("#end-q",{{opacity:0}},{{opacity:1,duration:0.5}},0.7);
  tl.fromTo("#end-info",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},0.9);
  window.__timelines["end"] = tl;
</script>
</template>
"""

(P / "compositions").mkdir(exist_ok=True)
(P / "compositions/hook.html").write_text(hook, encoding="utf-8")
(P / "compositions/end.html").write_text(end, encoding="utf-8")
hosts = [f'<div id="hook" data-composition-id="hook" data-composition-src="compositions/hook.html" data-start="0" data-duration="{HOOK}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>']
sfx = []
n = 0
for (cid, img, name, price, num), st, d in zip(ITEMS, starts, SLOT):
    (P / f"compositions/{cid}.html").write_text(reveal(cid, img, name, price, num, d), encoding="utf-8")
    hosts.append(f'<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>')
    sfx.append(f'<audio id="klik{n}" class="clip" src="assets/sfx/klik.wav" data-start="{st+0.12:.2f}" data-duration="0.57" data-track-index="{3+3*n}" data-volume="0.55"></audio>')
    sfx.append(f'<audio id="sjaj{n}" class="clip" src="assets/sfx/sjaj.wav" data-start="{st+0.6:.2f}" data-duration="0.78" data-track-index="{4+3*n}" data-volume="0.35"></audio>')
    sfx.append(f'<audio id="whoosh{n}" class="clip" src="assets/sfx/whoosh.wav" data-start="{st-0.25:.2f}" data-duration="0.39" data-track-index="{5+3*n}" data-volume="0.35"></audio>')
    n += 1
hosts.append(f'<div id="end" data-composition-id="end" data-composition-src="compositions/end.html" data-start="{END_START}" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>')
sfx.append(f'<audio id="ding" class="clip" src="assets/sfx/ding.wav" data-start="{END_START+0.1:.2f}" data-duration="1.84" data-track-index="16" data-volume="0.4"></audio>')

index = f"""<!doctype html>
<html lang="bs">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#0a0706}}
  #root{{width:100%;height:100%;background:#0a0706}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
  {chr(10).join('  '+h for h in hosts)}
  <audio id="muzika" class="clip" src="assets/muzika.m4a" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-volume="0.9"></audio>
  {chr(10).join('  '+s for s in sfx)}
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
(P / "index.html").write_text(index, encoding="utf-8")
print("total", TOTAL, "starts", starts, "end", END_START)
