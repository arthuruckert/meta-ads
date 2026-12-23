"""Build one landing page per niche: /<slug>/index.html.
CSS is pulled from the main index.html so the look stays in sync. Run: python3 scripts/build_niches.py"""
import html
import re
from pathlib import Path

from niches import NICHES, PLAN_FULL, PLAN_META, PRICE_FULL, PRICE_META, SPEND_CHIPS

ROOT = Path(__file__).resolve().parent.parent
main = (ROOT / "index.html").read_text(encoding="utf-8")
BASE_CSS = re.search(r"<style>(.*?)</style>", main, re.S).group(1)

EXTRA_CSS = """
/* niche pages */
.header .wrap > .btn { flex: none; }
.pains { display: grid; gap: 14px; grid-template-columns: minmax(0, 1fr); }
@media (min-width: 760px) { .pains { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.pain { border: 1px solid var(--line); border-radius: 14px; padding: 22px; background: rgba(11,15,25,0.55); min-width: 0; }
.pain .x { width: 30px; height: 30px; border-radius: 8px; display: grid; place-items: center; background: rgba(255,122,122,0.12); color: var(--danger); margin-bottom: 14px; }
.pain h3 { font-size: 18px; margin-bottom: 8px; }
.pain p { color: var(--muted); font-size: 14.5px; }
.plans { display: grid; gap: 18px; grid-template-columns: minmax(0, 1fr); max-width: 900px; }
@media (min-width: 760px) { .plans { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.plan { border: 1px solid var(--line-strong); border-radius: var(--radius); padding: clamp(22px, 3vw, 30px); background: rgba(11,15,25,0.75); display: flex; flex-direction: column; gap: 16px; min-width: 0; }
.plan.top { border-color: var(--accent); background: linear-gradient(180deg, rgba(63,224,255,0.08), rgba(11,15,25,0.85)); }
.plan .price { display: flex; align-items: baseline; gap: 6px; }
.plan .price .num { font-size: clamp(40px, 5vw, 52px); line-height: 1; }
.plan .price span:last-child { color: var(--muted); font-size: 15px; }
.plan h3 { font-size: 20px; }
.plan .sub { color: var(--muted); font-size: 14px; margin-top: -8px; }
.plan ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }
.plan li { display: flex; gap: 10px; font-size: 14.5px; }
.plan li svg { flex: none; width: 18px; height: 18px; margin-top: 2px; color: var(--accent-2); }
.plan .btn { margin-top: auto; }
.plan .badge { align-self: flex-start; font-family: var(--font-mono); font-size: 10.5px; letter-spacing: .08em; text-transform: uppercase; color: var(--accent-ink); background: linear-gradient(92deg, var(--accent), var(--accent-2)); padding: 5px 9px; border-radius: 6px; }
.note { color: var(--muted); font-size: 13.5px; margin-top: 18px; max-width: 70ch; }
.faq { display: grid; gap: 10px; max-width: 820px; }
.faq details { border: 1px solid var(--line); border-radius: 12px; background: rgba(11,15,25,0.55); padding: 16px 18px; }
.faq summary { cursor: pointer; font-weight: 600; list-style: none; display: flex; justify-content: space-between; gap: 12px; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: "+"; color: var(--accent); font-family: var(--font-mono); }
.faq details[open] summary::after { content: "\\2212"; }
.faq details p { color: var(--muted); font-size: 14.5px; margin-top: 10px; }
"""

CHECK = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="8.5" opacity=".35"/><path d="M6 10.5l2.6 2.6L14 7.5"/></svg>'
ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
XICON = '<svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8"/></svg>'
CAL = "https://calendly.com/ruckert_/strategic-session"

e = html.escape


def chips(group, values):
    b = "".join(f'<button type="button" class="chip" data-v="{e(v)}">{e(v)}</button>' for v in values)
    return f'<div class="chips" data-group="{group}" role="group">{b}</div><input type="hidden" name="{group}" id="{group}">'


def li(items):
    return "".join(f"<li>{CHECK}<span>{e(t)}</span></li>" for t in items)


def faq(n):
    qa = [
        ("Is the ad budget included in the price?",
         f"No. The ${PRICE_META} or ${PRICE_FULL:,} a month is for the work. Your ad budget is paid by you straight to Meta on your own card, and you decide how much. Nothing is marked up."),
        ("Are the leads shared with other companies?",
         "No. They come from ads that run under your business name, so every person who fills the form asked to hear from you and only you."),
        ("How do the leads reach me?",
         "People fill a short form right inside Facebook or Instagram without leaving the app. Their name and phone are sent to you as soon as they submit, so you can call while they are still interested."),
        ("What do you need from me to start?",
         "Access to your Facebook page and ad account, a few real photos of your work and the area you serve. I write the ads and set everything up."),
        ("Who runs my account?",
         "I do, personally. I am a Meta media buyer with 4+ years and 60+ brands across the USA, Europe and Australia, including about $500K a month on a single multi-location account."),
    ]
    if n["slug"] == "sushi-restaurants":
        qa[1] = ("Do I need a delivery app for this?",
                 "No. The ads bring guests to your door or to your own ordering line, so you are not handing a cut of every order to an app.")
        qa[2] = ("How do guests claim the offer?",
                 "They tap the ad and fill a short form inside Facebook or Instagram with their name and phone. You get the contact right away and they show the offer when they come in.")
        qa[3] = ("What do you need from me to start?",
                 "Access to your Facebook page and ad account, real photos of your dishes and the offer you are comfortable giving. I write the ads and set everything up.")
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in qa)


def page(n):
    slug = n["slug"]
    angles = "".join(
        f'<div class="node reveal" data-delay="{i}"><div class="n">0{i + 1}</div><h3>{e(t)}</h3><p>{e(p)}</p></div>'
        for i, (t, p) in enumerate(n["angles"]))
    pains = "".join(
        f'<div class="pain reveal" data-delay="{i}"><div class="x">{XICON}</div><h3>{e(t)}</h3><p>{e(p)}</p></div>'
        for i, (t, p) in enumerate(n["pain_cards"]))
    biz_label = "Restaurant name and city" if slug == "sushi-restaurants" else "Business name and city"
    return f"""<!doctype html>
<html lang="en" class="js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(n['title'])}</title>
<meta name="description" content="{e(n['desc'])}">
<meta property="og:title" content="{e(n['title'])}">
<meta property="og:description" content="{e(n['desc'])}">
<meta property="og:type" content="website">
<meta property="og:image" content="../assets/arthur.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700&family=Manrope:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{BASE_CSS}{EXTRA_CSS}</style>
<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '2025216491254286');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id=2025216491254286&ev=PageView&noscript=1"/></noscript>
<!-- End Meta Pixel Code -->
</head>
<body>
<script>document.documentElement.classList.add("js")</script>

<canvas id="bg" aria-hidden="true"></canvas>
<div class="glow a" aria-hidden="true"></div>
<div class="glow b" aria-hidden="true"></div>

<header class="header">
  <div class="wrap">
    <a class="logo" href="#top"><span class="dot"></span>Arthur Rückert</a>
    <a class="btn sm" href="#form">Get my free plan</a>
  </div>
</header>

<main id="top">

<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="pill"><span class="live"></span><span>{e(n['tag'])}</span></span>
      <h1>{n['h1']}</h1>
      <p class="lede">{n['lede']}</p>
      <ul class="checks">{li(n['checks'])}</ul>
      <div class="hero-cta">
        <a class="btn" href="#form"><span>Get my free plan</span>{ARROW}</a>
        <span class="hint">60 seconds · reply within 24h</span>
      </div>
      <div class="social">
        <img class="face" src="../assets/arthur.jpg" alt="Arthur Rückert" width="88" height="88">
        <span><b>Arthur Rückert</b> · Meta Ads media buyer · 4+ years, 60+ brands</span>
      </div>
    </div>

    <div class="card" id="form">
      <div class="card-inner">
        <form id="leadForm" method="POST" novalidate>
          <div class="card-head">
            <div>
              <h2>Get your free ad plan</h2>
              <p>60 seconds. I look at your area and your competitors and send you a plan within 24 hours.</p>
            </div>
          </div>

          <div class="steps" aria-hidden="true">
            <span class="bar on" data-bar="1"></span><span class="bar" data-bar="2"></span><span class="bar" data-bar="3"></span>
            <span class="lbl"><span id="stepNow">1</span>/3</span>
          </div>

          <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
          <input type="hidden" name="_subject" id="fsSubject" value="New lead · {e(slug)}">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="_replyto" id="fsReplyTo" value="">
          <input type="hidden" name="_next" id="fsNext" value="">
          <input type="hidden" name="niche" value="{e(slug)}">

          <div class="step active" data-step="1">
            <div class="field">
              <label for="business">{biz_label}</label>
              <input class="input" id="business" name="business" type="text" autocomplete="organization" placeholder="{e(n['biz_ph'])}">
            </div>
            <div class="field">
              <span class="q">{e(n['services_q'])}</span>
              {chips('service', n['services'])}
            </div>
            <p class="err" id="err1"></p>
            <div class="actions">
              <span></span>
              <button type="button" class="btn" data-next="2"><span>Continue</span>{ARROW}</button>
            </div>
          </div>

          <div class="step" data-step="2">
            <div class="field">
              <span class="q">What you spend on marketing per month (agency + ads)</span>
              {chips('spend', SPEND_CHIPS)}
            </div>
            <div class="field">
              <span class="q">{e(n['pains_q'])}</span>
              {chips('pain', n['pains'])}
            </div>
            <p class="err" id="err2"></p>
            <div class="actions">
              <button type="button" class="back" data-back="1">← Back</button>
              <button type="button" class="btn" data-next="3"><span>Continue</span>{ARROW}</button>
            </div>
          </div>

          <div class="step" data-step="3">
            <div class="field">
              <label for="name">Your name</label>
              <input class="input" id="name" name="name" type="text" autocomplete="name" placeholder="Name">
            </div>
            <div class="field">
              <label for="phone">Mobile phone</label>
              <input class="input" id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="(312) 000 0000">
            </div>
            <div class="field">
              <label for="email">Email</label>
              <input class="input" id="email" name="email" type="email" autocomplete="email" inputmode="email" placeholder="you@yourcompany.com">
            </div>
            <p class="err" id="err3"></p>
            <div class="actions">
              <button type="button" class="back" data-back="2">← Back</button>
              <button type="submit" class="btn" id="submitBtn"><span>Send my request</span>{ARROW}</button>
            </div>
          </div>

          <div class="step done" data-step="done">
            <div class="ok"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
            <h3>Request received.</h3>
            <p>I will put your plan together and reply within 24 hours. Want to talk sooner? Pick a time now.</p>
            <a class="btn" href="{CAL}?hide_gdpr_banner=1" target="_blank" rel="noopener"><span>Book a call on Calendly</span>{ARROW}</a>
          </div>

          <p class="fine">Your info is used only to reply to you. Prefer to talk first? <a href="{CAL}" target="_blank" rel="noopener">Book a 30 minute call</a>.</p>
        </form>
      </div>
    </div>
  </div>
</section>

<section class="section" id="pain">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="mono">The problem</span>
      <h2>{n['pain_h2']}</h2>
    </div>
    <div class="pains">{pains}</div>
  </div>
</section>

<section class="section" id="how">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="mono">What the ads go after</span>
      <h2>Ads aimed at the people <span class="grad">ready to hire you.</span></h2>
      <p>They see your ad on Facebook or Instagram, tap it and fill a short form without leaving the app. You get their name and phone right away.</p>
    </div>
    <div class="flow">{angles}</div>
  </div>
</section>

<section class="stats">
  <div class="wrap">
    <div class="stat reveal"><div class="num" data-count="5.5" data-prefix="$" data-suffix="M" data-dec="1">$5.5M</div><div class="lab">Meta spend managed in 2026 on one multi-location account</div></div>
    <div class="stat reveal" data-delay="1"><div class="num" data-count="114381" data-sep="1">114,381</div><div class="lab">purchases on that account at a $48.33 cost each</div></div>
    <div class="stat reveal" data-delay="2"><div class="num" data-count="60" data-suffix="+">60+</div><div class="lab">brands run across the USA, Europe and Australia</div></div>
    <div class="stat reveal" data-delay="3"><div class="num" data-count="4" data-suffix="+">4+</div><div class="lab">years buying Meta ads full time</div></div>
  </div>
</section>

<section class="section" id="pricing">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="mono">Pricing</span>
      <h2>Two plans. <span class="grad">No mystery fees.</span></h2>
      <p>A flat monthly fee for the work. Your ad budget goes straight to Meta, on your card, and you decide how much.</p>
    </div>
    <div class="plans">
      <div class="plan reveal">
        <h3>Meta Only</h3>
        <p class="sub">I run your Meta ads. You handle the rest.</p>
        <div class="price"><span class="num">${PRICE_META}</span><span>/ month</span></div>
        <ul>{li(PLAN_META)}</ul>
        <a class="btn ghost" href="#form"><span>Start with Meta Only</span>{ARROW}</a>
      </div>
      <div class="plan top reveal" data-delay="1">
        <span class="badge">Complete</span>
        <h3>Complete</h3>
        <p class="sub">Ads, creatives and follow up, done for you.</p>
        <div class="price"><span class="num">${PRICE_FULL:,}</span><span>/ month</span></div>
        <ul>{li(PLAN_FULL)}</ul>
        <a class="btn" href="#form"><span>Get the Complete plan</span>{ARROW}</a>
      </div>
    </div>
    <p class="note reveal">Ad spend is not included in either plan. It is billed by Meta directly to you.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="mono">Questions</span>
      <h2>Straight answers.</h2>
    </div>
    <div class="faq reveal">{faq(n)}</div>
  </div>
</section>

<section class="final">
  <div class="wrap reveal">
    <span class="mono">Free ad plan</span>
    <h2 style="margin-top:14px">{n['final_h2']}</h2>
    <p>Three short steps. I reply within 24 hours with a plan for your area.</p>
    <a class="btn" href="#form"><span>Get my free plan</span>{ARROW}</a>
  </div>
</section>

</main>

<footer class="footer">
  <div class="wrap">
    <span>Arthur Rückert · Meta Ads for {e(n['who'])}</span>
    <nav>
      <a href="mailto:pe.ruckert@gmail.com">pe.ruckert@gmail.com</a>
      <a href="https://instagram.com/arthuruckert" target="_blank" rel="noopener">Instagram</a>
      <a href="https://www.linkedin.com/in/ruckert/" target="_blank" rel="noopener">LinkedIn</a>
    </nav>
  </div>
</footer>

<div class="sticky" id="sticky">
  <a class="btn" href="#form"><span>Get my free ad plan</span>{ARROW}</a>
</div>

<script>
{JS.replace('__NICHE__', slug)}
</script>
</body>
</html>
"""


JS = r"""(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var NICHE = '__NICHE__';

  var canvas = document.getElementById('bg');
  if (canvas && !reduce && canvas.getContext) {
    var ctx = canvas.getContext('2d'), W, H, pts = [], mouse = { x: -9999, y: -9999 }, raf, DPR = Math.min(window.devicePixelRatio || 1, 2);
    function resize() {
      W = canvas.clientWidth; H = canvas.clientHeight;
      canvas.width = W * DPR; canvas.height = H * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      var n = Math.max(34, Math.min(90, Math.round(W * H / 22000)));
      pts = [];
      for (var i = 0; i < n; i++) pts.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .25, vy: (Math.random() - .5) * .25, r: 1 + Math.random() * 1.4 });
    }
    function tick() {
      ctx.clearRect(0, 0, W, H);
      var i, j, p, q, d, link = Math.min(150, W / 7);
      for (i = 0; i < pts.length; i++) {
        p = pts[i]; p.x += p.vx; p.y += p.vy;
        var dx = mouse.x - p.x, dy = mouse.y - p.y, dm = Math.sqrt(dx * dx + dy * dy);
        if (dm < 160) { p.x -= dx / dm * .6; p.y -= dy / dm * .6; }
        if (p.x < -10) p.x = W + 10; if (p.x > W + 10) p.x = -10; if (p.y < -10) p.y = H + 10; if (p.y > H + 10) p.y = -10;
      }
      for (i = 0; i < pts.length; i++) {
        p = pts[i];
        for (j = i + 1; j < pts.length; j++) {
          q = pts[j]; d = Math.hypot(p.x - q.x, p.y - q.y);
          if (d < link) { ctx.strokeStyle = 'rgba(63,224,255,' + (0.16 * (1 - d / link)) + ')'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke(); }
        }
        ctx.fillStyle = 'rgba(123,255,201,0.55)'; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
      }
      raf = requestAnimationFrame(tick);
    }
    resize(); tick();
    window.addEventListener('resize', resize);
    window.addEventListener('pointermove', function (e) { mouse.x = e.clientX; mouse.y = e.clientY; }, { passive: true });
    document.addEventListener('visibilitychange', function () { if (document.hidden) cancelAnimationFrame(raf); else tick(); });
  }

  var revealEls = document.querySelectorAll('.reveal');
  function countUp(el) {
    if (el.dataset.done || reduce) return; el.dataset.done = '1';
    var end = parseFloat(el.dataset.count), dec = parseInt(el.dataset.dec || '0', 10), pre = el.dataset.prefix || '', suf = el.dataset.suffix || '', sep = el.dataset.sep === '1';
    var t0 = performance.now(), dur = 1400;
    function fmt(v) { var s = v.toFixed(dec); if (sep) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ','); return pre + s + suf; }
    (function frame(t) {
      var k = Math.min(1, (t - t0) / dur); k = 1 - Math.pow(1 - k, 3);
      el.textContent = fmt(end * k);
      if (k < 1) requestAnimationFrame(frame); else el.textContent = fmt(end);
    })(t0);
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); en.target.querySelectorAll('[data-count]').forEach(countUp); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
    setTimeout(function () { revealEls.forEach(function (el) { el.classList.add('in'); }); }, 2500);
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  }

  var sticky = document.getElementById('sticky'), formCard = document.getElementById('form');
  if (sticky && formCard && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (en) { sticky.classList.toggle('hide', en[0].isIntersecting); }, { threshold: 0.2 }).observe(formCard);
  }

  var ENDPOINT_AJAX = 'https://formsubmit.co/ajax/pe.ruckert@gmail.com';
  var ENDPOINT_FORM = 'https://formsubmit.co/pe.ruckert@gmail.com';
  var form = document.getElementById('leadForm');
  var steps = form.querySelectorAll('.step');
  var current = 1;
  function show(n) {
    steps.forEach(function (s) { s.classList.toggle('active', s.dataset.step === String(n)); });
    form.querySelectorAll('.bar').forEach(function (b) { b.classList.toggle('on', parseInt(b.dataset.bar, 10) <= (n === 'done' ? 3 : n)); });
    var now = document.getElementById('stepNow'); if (now && n !== 'done') now.textContent = n;
    if (n === 'done') form.querySelector('.steps').style.display = 'none';
    current = n;
    var first = form.querySelector('.step.active .input'); if (first && window.innerWidth >= 960) first.focus({ preventScroll: true });
  }
  form.querySelectorAll('.chips').forEach(function (group) {
    var hidden = document.getElementById(group.dataset.group);
    group.addEventListener('click', function (e) {
      var c = e.target.closest('.chip'); if (!c) return;
      group.querySelectorAll('.chip').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
      c.setAttribute('aria-pressed', 'true'); hidden.value = c.dataset.v;
      var err = group.closest('.step').querySelector('.err'); if (err) err.textContent = '';
    });
  });
  var MSG = { business: 'Add your business name and city.', service: 'Pick the jobs you want more of.', spend: 'Pick what you spend on marketing.', pain: 'Pick what bugs you most.', name: 'Add your name.', phone: 'Add a mobile number so I can reach you.', email: 'Add a valid email.', fail: 'The form could not be sent. Email me at pe.ruckert@gmail.com or book directly on Calendly.', preview: 'Could not save from this preview. Email me at pe.ruckert@gmail.com or book directly on Calendly.', sending: 'Sending…' };
  function val(id) { return form.querySelector('#' + id).value.trim(); }
  function mark(id, bad) { form.querySelector('#' + id).setAttribute('aria-invalid', bad ? 'true' : 'false'); }
  function validate(n) {
    var err = document.getElementById('err' + n), msg = '';
    if (n === 1) { if (!val('business')) { msg = MSG.business; mark('business', true); } else { mark('business', false); if (!val('service')) msg = MSG.service; } }
    if (n === 2) { if (!val('spend')) msg = MSG.spend; else if (!val('pain')) msg = MSG.pain; }
    if (n === 3) {
      if (!val('name')) { msg = MSG.name; mark('name', true); } else mark('name', false);
      var ph = val('phone').replace(/\D/g, '');
      if (!msg && ph.length < 10) { msg = MSG.phone; mark('phone', true); } else if (!msg) mark('phone', false);
      if (!msg && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val('email'))) { msg = MSG.email; mark('email', true); } else if (!msg) mark('email', false);
    }
    err.textContent = msg; return !msg;
  }
  form.addEventListener('click', function (e) {
    var next = e.target.closest('[data-next]'), back = e.target.closest('[data-back]');
    if (next && validate(current)) show(parseInt(next.dataset.next, 10));
    if (back) show(parseInt(back.dataset.back, 10));
  });
  form.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && e.target.classList.contains('input') && current !== 3) { e.preventDefault(); if (validate(current)) show(current + 1); }
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!validate(3)) return;
    var sb = document.getElementById('submitBtn'), label = sb.querySelector('span'), orig = label.textContent;
    sb.disabled = true; label.textContent = MSG.sending;
    var subject = 'New lead · ' + NICHE + ' · ' + val('business');
    document.getElementById('fsSubject').value = subject;
    document.getElementById('fsReplyTo').value = val('email');
    document.getElementById('fsNext').value = location.origin + location.pathname + location.search + '#sent';
    var payload = {
      _subject: subject, _template: 'table', _replyto: val('email'),
      _honey: form.querySelector('[name="_honey"]').value,
      niche: NICHE, business: val('business'), service: val('service'), monthly_marketing_spend: val('spend'), biggest_pain: val('pain'),
      name: val('name'), phone: val('phone'), email: val('email'), page: location.href
    };
    if (window.claude && typeof window.claude.use === 'function') {
      window.claude.use('db').then(function (db) {
        if (!db) throw new Error('no_db');
        var row = {}; Object.keys(payload).forEach(function (k) { if (k.charAt(0) !== '_') row[k] = payload[k]; });
        row.createdAt = new Date().toISOString();
        return db.collection('leads').add(row);
      }).then(function () { done(); })
        .catch(function () { document.getElementById('err3').textContent = MSG.preview; sb.disabled = false; label.textContent = orig; });
      return;
    }
    var ctrl = ('AbortController' in window) ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, 8000) : null;
    fetch(ENDPOINT_AJAX, {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(payload), signal: ctrl ? ctrl.signal : undefined
    }).then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.json(); })
      .then(function (data) { if (data && data.success === false) throw new Error('rejected'); clearTimeout(timer); done(); })
      .catch(function () {
        clearTimeout(timer);
        if (location.protocol === 'file:') { document.getElementById('err3').textContent = MSG.fail; sb.disabled = false; label.textContent = orig; return; }
        form.setAttribute('action', ENDPOINT_FORM);
        form.submit();
      });
  });
  function done() {
    show('done');
    if (window.fbq) { try { fbq('track', 'Lead', { content_name: NICHE }); } catch (err) {} }
    try { if (history.replaceState) history.replaceState(null, '', location.pathname + location.search); } catch (err) {}
  }
  if (location.hash === '#sent') { done(); try { document.getElementById('form').scrollIntoView({ block: 'center' }); } catch (err) {} }
})();"""

if __name__ == "__main__":
    for n in NICHES:
        out = ROOT / n["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        text = page(n)
        assert "—" not in text, n["slug"] + " has an em dash"
        out.write_text(text, encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
