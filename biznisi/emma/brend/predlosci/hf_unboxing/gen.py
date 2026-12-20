# HyperFrames reels "Šta je u kutiji?" (Emma's Jewelry, 23.12.2026) – unboxing iz koda
import pathlib
P = pathlib.Path(__file__).parent
W, H = 1080, 1920
IMG = "n_zeleni_kam.jpg"
NAME = "Srebrna narukvica<br>sa zelenim kamenovima"
NOTE = "Srebro 925 · 10 g"
PRICE = "150 KM"
UNBOX = 12.6   # scena kutije i proizvoda
END = 4.5
TOTAL = round(UNBOX + END, 2)

CSS = """
  #root{position:absolute;inset:0;overflow:hidden;background:radial-gradient(90% 60% at 50% 42%,#2b0a13 0%,#0a0706 72%);font-family:'Montserrat',sans-serif;color:#f6ecd9}
  .gold{background:linear-gradient(100deg,#f8e6b6,#d1a85e 42%,#f3dca4 68%,#a9803f);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 .09em}
"""
STAR = '<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M50 0 C54 38 62 46 100 50 C62 54 54 62 50 100 C46 62 38 54 0 50 C38 46 46 38 50 0Z" fill="#fff6dc"/></svg>'
stars = [(250, 560, 60), (820, 620, 46), (300, 980, 40), (790, 1020, 54), (540, 470, 34)]
star_html = "".join(f'<div id="u-s{i}" class="star" style="left:{x-s//2}px;top:{y-s//2}px;width:{s}px;height:{s}px">{STAR}</div>' for i, (x, y, s) in enumerate(stars))
star_tw = "".join(
    f'tl.fromTo("#u-s{i}",{{scale:0,rotation:-30,opacity:0}},{{scale:1,rotation:25,opacity:1,duration:0.3,ease:"power2.out"}},{2.75+i*0.12:.2f});'
    f'tl.to("#u-s{i}",{{scale:0,rotation:80,opacity:0,duration:0.45,ease:"power2.in"}},{3.1+i*0.12:.2f});'
    for i in range(len(stars)))

unbox = f"""<template>
<style>{CSS}
  #u-hook{{position:absolute;left:60px;right:60px;top:310px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:118px;line-height:1.02}}
  #u-box{{position:absolute;left:270px;top:760px;width:540px;height:560px}}
  #u-body{{position:absolute;left:20px;right:20px;top:140px;bottom:0;border-radius:10px;
    background:linear-gradient(160deg,#7a1a2c 0%,#5a1020 55%,#3e0a16 100%);box-shadow:0 40px 80px rgba(0,0,0,.6),inset 0 -20px 40px rgba(0,0,0,.35)}}
  #u-vband{{position:absolute;left:50%;top:0;bottom:0;width:70px;margin-left:-35px;background:linear-gradient(90deg,#a9803f,#f3dca4 45%,#d1a85e 60%,#a9803f)}}
  #u-lid{{position:absolute;left:0;right:0;top:60px;height:120px;border-radius:12px;transform-origin:50% 100%;
    background:linear-gradient(160deg,#8c2034 0%,#651426 60%,#4a0c1a 100%);box-shadow:0 18px 30px rgba(0,0,0,.45)}}
  #u-lidband{{position:absolute;left:50%;top:0;bottom:0;width:76px;margin-left:-38px;background:linear-gradient(90deg,#a9803f,#f3dca4 45%,#d1a85e 60%,#a9803f)}}
  #u-bow{{position:absolute;left:50%;top:-58px;width:240px;height:110px;margin-left:-120px}}
  .loop{{position:absolute;top:10px;width:120px;height:80px;border:22px solid #e3c27f;border-radius:50%;box-sizing:border-box}}
  #u-loopL{{left:0;transform:rotate(-18deg)}} #u-loopR{{right:0;transform:rotate(18deg)}}
  #u-knot{{position:absolute;left:50%;top:32px;width:46px;height:46px;margin-left:-23px;border-radius:12px;background:#f3dca4}}
  #u-glow{{position:absolute;left:140px;top:560px;width:800px;height:800px;border-radius:50%;
    background:radial-gradient(closest-side,rgba(255,236,200,.85),rgba(255,214,150,.25) 55%,rgba(255,214,150,0));mix-blend-mode:screen}}
  #u-ph{{position:absolute;left:180px;top:230px;width:720px;height:900px;overflow:hidden;border-radius:26px;
    box-shadow:0 40px 90px rgba(0,0,0,.6),0 0 0 2px rgba(216,178,108,.5)}}
  #u-img{{width:100%;height:100%;object-fit:cover}}
  #u-sweep{{position:absolute;top:-10%;left:0;width:55%;height:120%;mix-blend-mode:screen;
    background:radial-gradient(closest-side,rgba(255,240,210,.45),rgba(255,240,210,.15) 55%,rgba(255,240,210,0))}}
  .star{{position:absolute;filter:drop-shadow(0 0 10px rgba(255,235,190,.9))}}
  #u-cap{{position:absolute;left:110px;right:150px;top:1165px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px}}
  #u-name{{font-family:'Playfair Display',serif;font-weight:700;font-size:46px;line-height:1.15}}
  #u-note{{font-size:28px;color:#c9b79a;margin-top:10px;font-weight:600}}
  #u-price{{flex:none;font-weight:800;font-size:58px;color:#120b08;background:linear-gradient(100deg,#f8e6b6,#d1a85e 50%,#f3dca4);padding:14px 34px;border-radius:999px}}
</style>
<div id="root" data-composition-id="unbox" data-width="{W}" data-height="{H}">
  <div id="u-hook"><span class="gold">Šta je<br>u kutiji?</span> 🎁</div>
  <div id="u-glow"></div>
  <div id="u-ph"><img id="u-img" src="assets/img/{IMG}"><div id="u-sweep"></div></div>
  <div id="u-box">
    <div id="u-body"><div id="u-vband"></div></div>
    <div id="u-lid"><div id="u-lidband"></div>
      <div id="u-bow"><div id="u-loopL" class="loop"></div><div id="u-loopR" class="loop"></div><div id="u-knot"></div></div>
    </div>
  </div>
  <div id="u-stars" data-layout-ignore>{star_html}</div>
  <div id="u-cap"><div><div id="u-name">{NAME}</div><div id="u-note">{NOTE}</div></div><div id="u-price">{PRICE}</div></div>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  // hook: kutija se lagano njiše
  tl.fromTo("#u-box",{{rotation:0,y:0}},{{rotation:-3,duration:0.12,ease:"sine.inOut"}},0.7);
  tl.to("#u-box",{{rotation:3,duration:0.14,ease:"sine.inOut"}},0.82);
  tl.to("#u-box",{{rotation:0,duration:0.12,ease:"sine.inOut"}},0.96);
  tl.to("#u-box",{{rotation:-2.5,duration:0.12,ease:"sine.inOut"}},1.35);
  tl.to("#u-box",{{rotation:2.5,duration:0.14,ease:"sine.inOut"}},1.47);
  tl.to("#u-box",{{rotation:0,duration:0.12,ease:"sine.inOut"}},1.61);
  // mašna se odveže, poklopac odleti
  tl.fromTo("#u-bow",{{scale:1,opacity:1}},{{scale:1.5,opacity:0,duration:0.35,ease:"power2.in"}},1.9);
  tl.fromTo("#u-lid",{{y:0,rotation:0}},{{y:-520,rotation:-16,x:-120,duration:0.7,ease:"power3.in"}},2.25);
  tl.to("#u-lid",{{opacity:0,duration:0.25}},2.75);
  tl.fromTo("#u-glow",{{opacity:0,scale:0.4}},{{opacity:1,scale:1.15,duration:0.5,ease:"power2.out"}},2.55);
  tl.to("#u-glow",{{opacity:0,scale:1.4,duration:0.9,ease:"power2.in"}},3.4);
  {star_tw}
  // proizvod izlazi iz kutije
  tl.fromTo("#u-ph",{{y:420,scale:0.45,opacity:0}},{{y:0,scale:1,opacity:1,duration:1.0,ease:"power3.out"}},3.05);
  tl.to("#u-box",{{y:600,opacity:0,duration:0.5,ease:"power2.in"}},2.8);
  tl.fromTo("#u-hook",{{opacity:1,y:0}},{{opacity:0,y:-30,duration:0.4,ease:"power2.in"}},2.7);
  tl.fromTo("#u-img",{{scale:1.0}},{{scale:1.12,duration:7.5,ease:"none"}},3.6);
  tl.fromTo("#u-sweep",{{xPercent:-130}},{{xPercent:220,duration:1.4,ease:"power2.inOut"}},4.0);
  tl.set("#u-sweep",{{xPercent:-130}},8.1);tl.to("#u-sweep",{{xPercent:220,duration:1.4,ease:"power2.inOut"}},8.2);
  tl.fromTo("#u-name",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},4.2);
  tl.fromTo("#u-note",{{opacity:0}},{{opacity:1,duration:0.5}},4.5);
  tl.fromTo("#u-price",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.45,ease:"back.out(2)"}},4.8);
  window.__timelines["unbox"] = tl;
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
  <div id="end-title"><span class="gold">Kome biste<br>je poklonili?</span></div>
  <div id="end-q">Označite tu osobu u komentaru 👇</div>
  <div id="end-info"><b>Prekinute mladosti 8, Tuzla</b><br>Dostava u cijeloj BiH · pouzećem<br>Certifikat uz svaki komad</div>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#end-logo",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},0.1);
  tl.fromTo("#end-title",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},0.3);
  tl.fromTo("#end-q",{{opacity:0}},{{opacity:1,duration:0.5}},0.7);
  tl.fromTo("#end-info",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},0.9);
  window.__timelines["end"] = tl;
</script>
</template>
"""
(P / "compositions").mkdir(exist_ok=True)
(P / "compositions/unbox.html").write_text(unbox, encoding="utf-8")
(P / "compositions/end.html").write_text(end, encoding="utf-8")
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
  <div id="unbox" data-composition-id="unbox" data-composition-src="compositions/unbox.html" data-start="0" data-duration="{UNBOX}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
  <div id="end" data-composition-id="end" data-composition-src="compositions/end.html" data-start="{UNBOX}" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
  <audio id="muzika" class="clip" src="assets/muzika.m4a" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-volume="0.85"></audio>
  <audio id="sfx-whoosh1" class="clip" src="assets/sfx/whoosh.wav" data-start="1.9" data-duration="0.39" data-track-index="3" data-volume="0.4"></audio>
  <audio id="sfx-kutija" class="clip" src="assets/sfx/kutija.wav" data-start="2.2" data-duration="1.39" data-track-index="4" data-volume="0.5"></audio>
  <audio id="sfx-sjaj" class="clip" src="assets/sfx/sjaj.wav" data-start="2.7" data-duration="0.78" data-track-index="5" data-volume="0.4"></audio>
  <audio id="sfx-ding" class="clip" src="assets/sfx/ding.wav" data-start="4.8" data-duration="1.84" data-track-index="6" data-volume="0.35"></audio>
  <audio id="sfx-whoosh2" class="clip" src="assets/sfx/whoosh.wav" data-start="{UNBOX-0.2:.2f}" data-duration="0.39" data-track-index="7" data-volume="0.35"></audio>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
(P / "index.html").write_text(index, encoding="utf-8")
print("total", TOTAL)
