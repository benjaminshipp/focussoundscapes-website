#!/usr/bin/env python3
"""Builds the Focus Soundscapes website into the folder above this one.

Edit the text in this file, then run:  python3 _build/build.py
Pages are flat files (commissions.html), which GitHub Pages also serves at /commissions,
so every address matches the old site.
"""
import hashlib
import pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_URL = "https://www.focussoundscapes.com"
EMAIL = "focussoundscapes@gmail.com"
YOUTUBE = "https://www.youtube.com/@FocusSoundscapesMusic"
ASSET_V = hashlib.md5((ROOT / "assets/css/site.css").read_bytes() + (ROOT / "assets/js/site.js").read_bytes()).hexdigest()[:8]


def icon(paths):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.53.85l10.2-6.5a1 1 0 0 0 0-1.7L9.53 4.65A1 1 0 0 0 8 5.5z"/></svg>'


def page(file, title, description, body, base="", index=True):
    path = "/" if file == "index.html" else "/" + file.removesuffix(".html")
    robots = "" if index else '<meta name="robots" content="noindex">\n'
    html = f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
{robots}<link rel="canonical" href="{SITE_URL}{path}">
<meta name="theme-color" content="#04050d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Focus Soundscapes">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{SITE_URL}{path}">
<meta property="og:image" content="{SITE_URL}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{base}favicon.png">
<link rel="apple-touch-icon" href="{base}apple-touch-icon.png">
<link rel="stylesheet" href="{base}assets/css/site.css?v={ASSET_V}">
<script>document.documentElement.classList.remove('no-js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="logo" href="{base}index.html"><img src="{base}assets/img/logo.webp" alt="Focus Soundscapes home" width="1148" height="185"></a>
</header>

<main id="main">
{body.strip()}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>&copy; 2026 Focus Soundscapes</span>
    <nav aria-label="Footer">
      <a href="{base}commissions.html">Commissions</a>
      <a href="{base}index.html#contact">Contact</a>
      <a href="{YOUTUBE}" rel="noopener">YouTube</a>
    </nav>
  </div>
</footer>
<script src="{base}assets/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""
    (ROOT / file).write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- email contact

MAIL = icon('<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3.5 7l8.5 6 8.5-6"/>')
COPY = icon('<rect x="8.5" y="8.5" width="11" height="11" rx="2.2"/><path d="M15.5 8.5V6.2a1.7 1.7 0 0 0-1.7-1.7H6.2a1.7 1.7 0 0 0-1.7 1.7v7.6a1.7 1.7 0 0 0 1.7 1.7h2.3"/>')


def contact(subject, body="", button="Open mail app"):
    """The email address with a copy button and a button that opens a ready-made email."""
    href = f"mailto:{EMAIL}?subject={quote(subject)}" + (f"&amp;body={quote(body)}" if body else "")
    return f"""<div class="contact reveal">
        <p class="contact-email">{MAIL}<span>{EMAIL}</span></p>
        <div class="btn-row">
          <button class="btn btn-sm" type="button" data-copy="{EMAIL}">{COPY}<span data-copy-label aria-live="polite">Copy email address</span></button>
          <a class="btn btn-sm" href="{href}">{MAIL}{button}</a>
        </div>
      </div>"""


# ---------------------------------------------------------------- home

VIDEOS = [
    ("v2NjCGVxA8I", "outpost", "Blade Runner Outpost", "8 hours", "A bedroom above a neon city in the rain", 1280, 720),
    ("yw4WXw9kiDg", "rogue", "Rogue", "8 hours", "A red-lit concrete megastructure in a snowstorm", 800, 450),
    ("EQF52meJpyw", "complex", "Complex", "2 hours", "A vast concrete building in amber snow", 800, 450),
    ("XB0e7pI3Q8I", "kiosk", "Kiosk", "2 hours", "A glowing yellow kiosk in green rain", 800, 450),
]
COMMENTS = [
    ("there are a LOT of cyberpunk ambient videos out there on youtube but yours are consistently some of the best! absolutely top-notch sound design and mixing. keep 'em coming!", "@trnobles"),
    ("I play this when I pray and I close my eyes. This is the best sound on YouTube by far.", "@KazzyOfficial"),
    ("takes me out of this stressful world to another place to relax and re-charge the mind, thank you!", "@vince9593"),
    ("Wonderful balance on this, tense and calm.", "@HowardSmithSounds"),
]
videos = "\n        ".join(
    f'<a class="video" href="https://www.youtube.com/watch?v={v}" rel="noopener" aria-label="Listen to {name} on YouTube, {length}"><span class="art"><img src="assets/img/video-{img}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy"><span class="play">{PLAY}</span></span><span class="name">{name}<span>{length}</span></span></a>'
    for v, img, name, length, alt, w, h in VIDEOS)
comments = "\n        ".join(f"<figure><blockquote>{t}</blockquote><figcaption>{who}</figcaption></figure>" for t, who in COMMENTS)

page("index.html", "Focus Soundscapes Music",
     "Immersive audio and enveloping ambient music for focus, sleep and relaxation. A sound design project based in Sydney, Australia.", f"""
  <section class="hero img-home">
    <div class="wrap">
      <h1 class="reveal">Alternate states through frequencies…</h1>
      <p class="reveal">Focus Soundscapes (FS) is a sound design project based in Sydney, Australia that produces immersive audio and enveloping ambient music with various sonic qualities which have been proven to boost listener productivity, aid sleep &amp; promote relaxation.</p>
      <p class="reveal">The project provides thousands of hours of ambient audio, all originally produced with over ten years of production experience.</p>
      <div class="btn-row reveal"><a class="btn" href="commissions.html">Commissions</a><a class="btn" href="https://focusyn.audio/app" rel="noopener">iOS app</a></div>
    </div>
  </section>

  <div class="wrap rows">
    <section class="row reveal">
      <div class="media"><img class="photo" src="assets/img/studio.webp" alt="Ben's studio: a sampler, a production controller and a MIDI keyboard lit up in the dark" width="1200" height="1100"></div>
      <div class="copy">
        <h2>Practical production &amp; audio philosophy</h2>
        <p>An attention to detail is employed every session, with an emphasis placed on atmospheric mixing &amp; frequency balancing. Soundscapes are texturally diverse to ensure an ease-of-listening for long periods of time.</p>
        <p>At every step of the production process, care is taken to ensure a balanced final mix with minimal listener fatigue.</p>
      </div>
    </section>

    <section class="row flip reveal">
      <div class="media videos">
        {videos}
      </div>
      <div class="copy">
        <h2>25,000,000+ listeners</h2>
        <p>The Focus Soundscapes project on YouTube, known for Blade Runner-style ambience &amp; cyberpunk soundscapes, has a continually growing audience from all over the world seeking relaxation &amp; ambient content.</p>
        <p>Since 2023, the channel has been producing immersive soundscapes specifically for focus, sleep, relaxation &amp; imaginative purposes.</p>
      </div>
    </section>

    <section class="row reveal">
      <div class="media comments">
        {comments}
      </div>
      <div class="copy">
        <h2>Proven results</h2>
        <p>Countless anecdotes of improved focus, relaxation &amp; sleep from commenters, time and time again.</p>
        <p>Focus Soundscapes consistently helps many thousands of people through immersive worlds and audiovisual displays on YouTube.</p>
      </div>
    </section>
  </div>

  <section class="band img-contact" id="contact">
    <div class="wrap">
      <h2 class="reveal">Contact</h2>
      <p class="sub reveal">For commissions and business enquiries</p>
      <p class="reveal">Wallpaper requests and lessons aren’t available.</p>
      {contact("Focus Soundscapes enquiry")}
    </div>
  </section>
""")

# ---------------------------------------------------------------- commissions

INCLUDED = [
    ("One-on-one updates", "Direct communication during the production process including scheduled check-ins and project updates", '<path d="M4 5.5h16v10.5H11L6.5 20v-4H4z"/><path d="M8 9.5h8M8 12.5h5"/>'),
    ("Creative direction", "Custom sound design, composition, length, alternate versions &amp; sonic palette to fit your vision for the commission", '<path d="M2.5 12h2M7 8v8M11 4.5v15M15 8.5v7M19 6v12M21.5 12h0"/>'),
    ("Preferential mixing", "Professional mixing &amp; mastering stage optimised for your use case including loudness &amp; EQ preferences", '<path d="M6 4v16M12 4v16M18 4v16"/><path d="M4 9h4M10 15h4M16 7h4"/>'),
    ("Commercial licensing options", "Perpetual worldwide commercial licensing in your name for the final result", '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c5 5.2 5 11.8 0 17M12 3.5c-5 5.2-5 11.8 0 17"/>'),
    ("Deliverable revisions", "One revision round for each individual deliverable version", '<path d="M19.5 12a7.5 7.5 0 1 1-2.3-5.4L19.5 9"/><path d="M19.5 4.5V9H15"/>'),
    ("Custom formatting", "Delivery in your preferred format, sample rate &amp; bit depth", '<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4M9 14h1.500M12 11.500v5M15 13v2"/>'),
]
included = "\n      ".join(f'<div class="reveal">{icon(p)}<h3>{t}</h3><p>{d}</p></div>' for t, d, p in INCLUDED)

page("commissions.html", "Commissions | Focus Soundscapes Music",
     "Bespoke soundscape commissions for video games, apps, films, digital installations and other creative projects.", f"""
  <section class="hero img-commissions">
    <div class="wrap">
      <h1 class="reveal">Tailored to your sonic vision</h1>
      <p class="reveal">The lead producer behind Focus Soundscapes, Ben Shipp, provides bespoke soundscape commissions for video games, apps, films, digital installations &amp; other creative projects.</p>
      <p class="reveal">Your project's concept is placed at the forefront of consideration when producing the audio. During the process, every detail, from the sonic landscape and composition to the final mix, is carefully considered to bring you the atmosphere you're after.</p>
    </div>
  </section>

  <section class="wrap included">
    <h2 class="reveal">What’s included:</h2>
    <div class="grid">
      {included}
    </div>
  </section>

  <section class="band img-pads">
    <div class="wrap">
      <p class="reveal">Final pricing depends on the scope, duration and amount of versions required</p>
      <p class="sub reveal">Millions of listeners have already explored the sonic worlds of Focus Soundscapes</p>
      <h2 class="reveal">Be the next project that amplifies immersion</h2>
      <div class="reveal"><a class="btn" href="enquiry.html">Enquire now</a></div>
    </div>
  </section>

  <section class="wrap quotes" aria-label="Testimonials">
    <figure class="reveal"><blockquote>“The audio he generated was perfectly suited for the scene, and his attention to detail was excellent.”</blockquote><figcaption>Brian, ZenTube.com</figcaption></figure>
    <figure class="reveal"><blockquote>“He brings a high level of creativity and efficiency to any project, and his eagerness to explore new approaches made the entire sound design process exciting and truly collaborative. Combining our different perspectives felt completely natural. I highly recommend working with him!”</blockquote><figcaption>Orlando Orsen, Ethereal Odyssey</figcaption></figure>
    <div class="back reveal"><a class="btn" href="index.html">Return to Home</a></div>
  </section>
""")

# ---------------------------------------------------------------- enquiry

ASKS = [
    ("Your details", "Your name, company or organisation, and a website or social profile"),
    ("Project title", "The title or working title"),
    ("Project type", "Video game, app, film, art installation, audiobook or other"),
    ("Project description", "A brief explanation of your project including theme, genre &amp; scope"),
    ("Notes", "Anything else we should know?"),
]
asks = "".join(f"<li><strong>{t}</strong><span>{d}</span></li>" for t, d in ASKS)
template = "\r\n\r\n".join(["Name:", "Company or organisation:", "Website or social profile:", "Project title or working title:",
    "Project type (video game, app, film, art installation, audiobook, other):", "Project description (theme, genre and scope):", "Notes:"])

page("enquiry.html", "Enquiry | Focus Soundscapes Music", "Tell us about your project and commission a bespoke soundscape.", f"""
  <section class="band top img-enquiry">
    <div class="wrap">
      <h1 class="reveal">Commission enquiry</h1>
      <p class="sub reveal">Email us with a few details about your project</p>
      <ul class="asks reveal">{asks}</ul>
      {contact("Commission enquiry", template, "Start your email")}
    </div>
  </section>
""")

# ---------------------------------------------------------------- closed, 404, /home

def notice(file, title, heading, base="", button="Return to home"):
    page(file, title, "Focus Soundscapes: immersive audio and ambient music.", f"""
  <section class="hero full img-home">
    <div class="wrap">
      <h1 class="reveal">{heading}</h1>
      <div class="reveal"><a class="btn" href="{base}index.html">{button}</a></div>
    </div>
  </section>
""", base=base, index=False)


notice("ambientcontentsystem.html", "ACS Closed | Focus Soundscapes Music", "This feature is now closed")
notice("acs-enquiry.html", "ACS Closed | Focus Soundscapes Music", "This feature is now closed")
notice("404.html", "Page not found | Focus Soundscapes Music", "This page doesn’t exist", base="/")
(ROOT / "home.html").write_text(f'<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n<title>Focus Soundscapes Music</title>\n<link rel="canonical" href="{SITE_URL}/">\n<meta http-equiv="refresh" content="0; url=index.html">\n<a href="index.html">Focus Soundscapes home</a>\n</html>\n', encoding="utf-8")

# ---------------------------------------------------------------- terms

TERMS = (ROOT / "_build/terms.txt").read_text(encoding="utf-8")
sections, items = "", []


def flush():
    global sections, items
    if items:
        sections += "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>\n"
        items = []


for line in TERMS.splitlines():
    if not line.strip():
        continue
    if line.startswith("- "):
        items.append(line[2:])
        continue
    flush()
    if line.startswith("# "):
        sections += ("</section>\n" if sections else "") + f"<section>\n<h2>{line[2:]}</h2>\n"
    else:
        sections += f"<p>{line}</p>\n"
flush()
sections += "</section>"

page("terms-of-purchase.html", "Terms of Purchase | Focus Soundscapes Music", "Terms of Purchase for Ambient Content System.", f"""
  <section class="page-hero">
    <div class="wrap"><h1>Terms of Purchase</h1><p>Last updated on 24th of July, 2026</p></div>
  </section>
  <div class="wrap text-page">
{sections}
<div class="back"><a class="btn" href="ambientcontentsystem.html">Return to ACS</a></div>
  </div>
""")

urls = ["/", "/commissions", "/enquiry", "/terms-of-purchase"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
