# HyperFrames reels "Kako vam se čini?" (Emma's Jewelry, 30.12.2026) – trend: pitanje-hook (@zlataragoldshop)
import pathlib
P = pathlib.Path(__file__).parent
W, H = 1080, 1920
IMG = "n_bizantina.jpg"
NAME = "Srebrna narukvica<br>Bizantina"
NOTE = "Srebro 925"
PRICE = "186 KM"
SC = 13.0
END = 4.0
TOTAL = round(SC + END, 2)
CSS = """
  #root{position:absolute;inset:0;overflow:hidden;background:radial-gradient(90% 60% at 50% 42%,#2b0a13 0%,#0a0706 72%);font-family:'Montserrat',sans-serif;color:#f6ecd9}
  .gold{background:linear-gradient(100deg,#f8e6b6,#d1a85e 42%,#f3dca4 68%,#a9803f);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 .09em}
"""
chips = "".join(f'<div id="o-c{i}" class="chip">{i}</div>' for i in range(1, 11))
chip_tw = "".join(f'tl.fromTo("#o-c{i}",{{opacity:0,scale:0.3,y:30}},{{opacity:1,scale:1,y:0,duration:0.28,ease:"back.out(2.5)"}},{9.0+(i-1)*0.11:.2f});' for i in range(1, 11))
scene = f"""<template>
<style>{CSS}
  #o-hook{{position:absolute;left:50px;right:50px;top:300px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:112px;line-height:1.04}}
  #o-ph{{position:absolute;left:212px;top:200px;width:656px;height:820px;overflow:hidden;border-radius:26px;box-shadow:0 40px 90px rgba(0,0,0,.6),0 0 0 2px rgba(216,178,108,.5)}}
  #o-img{{width:100%;height:100%;object-fit:cover}}
  #o-sweep{{position:absolute;top:-10%;left:0;width:55%;height:120%;mix-blend-mode:screen;background:radial-gradient(closest-side,rgba(255,240,210,.45),rgba(255,240,210,.15) 55%,rgba(255,240,210,0))}}
  #o-cap{{position:absolute;left:130px;right:150px;top:1060px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px}}
  #o-name{{font-family:'Playfair Display',serif;font-weight:700;font-size:46px;line-height:1.15}}
  #o-note{{font-size:27px;color:#c9b79a;margin-top:10px;font-weight:600}}
  #o-price{{flex:none;font-weight:800;font-size:58px;color:#120b08;background:linear-gradient(100deg,#f8e6b6,#d1a85e 50%,#f3dca4);padding:14px 34px;border-radius:999px}}
  #o-rate{{position:absolute;left:110px;right:150px;top:1050px;text-align:center}}
  #o-rq{{font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:54px;margin-bottom:22px}}
  #o-chips{{display:flex;justify-content:center;gap:10px}}
  .chip{{width:62px;height:62px;border-radius:50%;border:2px solid rgba(216,178,108,.7);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:30px;color:#f6ecd9;background:rgba(20,10,10,.6)}}
  #o-c10{{color:#120b08;background:linear-gradient(100deg,#f8e6b6,#d1a85e 50%,#f3dca4)}}
</style>
<div id="root" data-composition-id="ocjena" data-width="{W}" data-height="{H}">
  <div id="o-ph"><img id="o-img" src="assets/img/{IMG}"><div id="o-sweep"></div></div>
  <div id="o-hook"><span class="gold">Kako vam<br>se čini ova<br>narukvica?</span></div>
  <div id="o-cap"><div><div id="o-name">{NAME}</div><div id="o-note">{NOTE}</div></div><div id="o-price">{PRICE}</div></div>
  <div id="o-rate"><div id="o-rq">Ocjena od 1 do 10?</div><div id="o-chips">{chips}</div></div>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  // hook preko zamućene fotografije
  tl.fromTo("#o-ph",{{filter:"blur(18px) brightness(0.45)",scale:1.08}},{{filter:"blur(18px) brightness(0.45)",scale:1.08,duration:0.01}},0);
  tl.fromTo("#o-hook",{{opacity:0,y:50,scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.6,ease:"power3.out"}},0.15);
  tl.to("#o-hook",{{scale:1.04,duration:1.6,ease:"sine.inOut"}},0.8);
  tl.to("#o-hook",{{opacity:0,y:-40,duration:0.4,ease:"power2.in"}},2.5);
  // otkrivanje
  tl.to("#o-ph",{{filter:"blur(0px) brightness(1)",scale:1,duration:0.8,ease:"power2.out"}},2.7);
  tl.fromTo("#o-img",{{scale:1.0}},{{scale:1.14,duration:10,ease:"none"}},2.9);
  tl.fromTo("#o-sweep",{{xPercent:-130}},{{xPercent:220,duration:1.4,ease:"power2.inOut"}},3.3);
  tl.set("#o-sweep",{{xPercent:-130}},7.0);tl.to("#o-sweep",{{xPercent:220,duration:1.4,ease:"power2.inOut"}},7.1);
  tl.fromTo("#o-name",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},3.9);
  tl.fromTo("#o-note",{{opacity:0}},{{opacity:1,duration:0.5}},4.2);
  tl.fromTo("#o-price",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.45,ease:"back.out(2)"}},4.6);
  tl.to("#o-cap",{{opacity:0,y:-20,duration:0.4,ease:"power2.in"}},8.5);
  // ocjena
  tl.fromTo("#o-rq",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.45,ease:"power3.out"}},8.8);
  {chip_tw}
  tl.to("#o-c10",{{scale:1.25,boxShadow:"0 0 40px rgba(255,220,150,.9)",duration:0.3,ease:"power2.out"}},10.6);
  tl.to("#o-c10",{{scale:1.1,duration:0.4,ease:"sine.inOut"}},10.9);
  window.__timelines["ocjena"] = tl;
</script>
</template>
"""
end = f"""<template>
<style>{CSS}
  #end-logo{{position:absolute;left:290px;top:300px;width:500px}}
  #end-title{{position:absolute;left:60px;right:60px;top:560px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:92px;line-height:1.06}}
  #end-q{{position:absolute;left:90px;right:90px;top:820px;text-align:center;font-size:40px;font-weight:600}}
  #end-info{{position:absolute;left:90px;right:90px;top:950px;padding-top:36px;border-top:2px solid rgba(216,178,108,.5);text-align:center;font-size:38px;line-height:1.7;font-weight:500}}
  #end-info b{{color:#f8e6b6}}
</style>
<div id="root" data-composition-id="end" data-width="{W}" data-height="{H}">
  <img id="end-logo" src="assets/img/logo.png">
  <div id="end-title"><span class="gold">Vaša ocjena?</span></div>
  <div id="end-q">Napišite broj od 1 do 10 u komentar 👇</div>
  <div id="end-info"><b>Prekinute mladosti 8, Tuzla</b><br>Dostava u cijeloj BiH · pouzećem<br>Certifikat uz svaki komad</div>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#end-logo",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},0.1);
  tl.fromTo("#end-title",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},0.3);
  tl.fromTo("#end-q",{{opacity:0}},{{opacity:1,duration:0.5}},0.6);
  tl.fromTo("#end-info",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},0.8);
  window.__timelines["end"] = tl;
</script>
</template>
"""
(P / "compositions").mkdir(exist_ok=True)
(P / "compositions/ocjena.html").write_text(scene, encoding="utf-8")
(P / "compositions/end.html").write_text(end, encoding="utf-8")
pops = "".join(f'  <audio id="sfx-pop{i}" class="clip" src="assets/sfx/pop.wav" data-start="{9.0+(i-1)*0.11:.2f}" data-duration="0.28" data-track-index="{10+i}" data-volume="0.22"></audio>\n' for i in range(1, 11, 3))
index = f"""<!doctype html>
<html lang="bs">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#0a0706}} #root{{width:100%;height:100%;background:#0a0706}}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
  <div id="ocjena" data-composition-id="ocjena" data-composition-src="compositions/ocjena.html" data-start="0" data-duration="{SC}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
  <div id="end" data-composition-id="end" data-composition-src="compositions/end.html" data-start="{SC}" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
  <audio id="muzika" class="clip" src="assets/muzika.m4a" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-volume="0.85"></audio>
  <audio id="sfx-whoosh1" class="clip" src="assets/sfx/whoosh.wav" data-start="2.55" data-duration="0.39" data-track-index="3" data-volume="0.4"></audio>
  <audio id="sfx-sjaj1" class="clip" src="assets/sfx/sjaj.wav" data-start="2.9" data-duration="0.78" data-track-index="4" data-volume="0.35"></audio>
  <audio id="sfx-ding" class="clip" src="assets/sfx/ding.wav" data-start="4.6" data-duration="1.84" data-track-index="5" data-volume="0.35"></audio>
  <audio id="sfx-sjaj2" class="clip" src="assets/sfx/sjaj.wav" data-start="10.6" data-duration="0.78" data-track-index="6" data-volume="0.4"></audio>
  <audio id="sfx-whoosh2" class="clip" src="assets/sfx/whoosh.wav" data-start="{SC-0.2:.2f}" data-duration="0.39" data-track-index="7" data-volume="0.35"></audio>
{pops}</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
(P / "index.html").write_text(index, encoding="utf-8")
print("total", TOTAL)
