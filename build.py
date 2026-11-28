"""Builds the static pages for the Tinxy Productions site.
Edit the content below, run `python3 build.py`, then commit the generated .html files."""

ICONS = {
    "video": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="13" height="14" rx="2"/><path d="M16 10l5-3v10l-5-3z"/></svg>',
    "ideas": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.4 1 1.1 1 1.8V16h5v-.3c0-.7.4-1.4 1-1.8A6 6 0 0 0 12 3z"/></svg>',
    "web": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/></svg>',
    "prod": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/></svg>',
}
ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

SERVICES = [
    ("video-editing.html", "video", "c-video", "Video editing", "Short-form clips, YouTube edits and adverts"),
    ("content-ideas.html", "ideas", "c-ideas", "Content ideas", "What to post, and how to make it land"),
    ("web-design.html", "web", "c-web", "Website design", "Fast, modern sites that bring in work"),
    ("production.html", "prod", "c-prod", "Production setups", "Podcast, stream and studio kit planned for you"),
]

def header(current):
    def cur(page):
        return ' aria-current="page"' if page == current else ""
    sub = "".join(
        f'<li><a href="{href}"{cur(href)}><span class="ico {cls}">{ICONS[ico]}</span><span>{name}<small>{blurb}</small></span></a></li>'
        for href, ico, cls, name, blurb in SERVICES
    )
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <nav aria-label="Main">
      <a class="mark" href="index.html"><i></i>Tinxy</a>
      <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
      <ul class="menu" id="menu">
        <li class="has-sub"><a href="index.html#services">Services</a><ul class="sub">{sub}</ul></li>
        <li><a href="work.html"{cur("work.html")}>Work</a></li>
        <li><a href="contact.html" class="cta-link"{cur("contact.html")}>Start a project</a></li>
      </ul>
    </nav>
  </div>
</header>'''

FOOTER = f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div><a class="mark" href="index.html"><i></i>Tinxy</a><p>Websites, video and content for businesses and creators across the UK.</p></div>
      <div><h4>Services</h4><ul>{"".join(f'<li><a href="{h}">{n}</a></li>' for h, _, _, n, _ in SERVICES)}</ul></div>
      <div><h4>Get in touch</h4><ul><li><a href="contact.html">Start a project</a></li><li><a href="mailto:tinxyproductionsltd@outlook.com">tinxyproductionsltd@outlook.com</a></li><li><a href="tel:+447518355263">07518 355263</a></li></ul></div>
    </div>
    <div class="base">© <span data-year>2026</span> Tinxy Productions Ltd</div>
  </div>
</footer>
<script src="main.js" defer></script>
</body>
</html>'''

def page(file, title, desc, body):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#121327">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
{header(file)}
<main id="main">
{body}
</main>
{FOOTER}'''
    with open(file, "w") as f:
        f.write(html)

def cta(title="Let's build yours.", text="Tell me what you need and I'll come back with ideas, usually the same day."):
    return f'''<section class="cta-band">
  <div class="wrap">
    <h2 class="reveal">{title}</h2>
    <p class="reveal" style="--d:.1s">{text}</p>
    <div class="row reveal" style="--d:.2s"><a class="btn light" href="contact.html">Start a project</a><a class="btn ghost" style="color:#fff;border-color:rgba(255,255,255,.35);background:transparent" href="work.html">See my work</a></div>
  </div>
</section>'''

def phero(ico, cls, title, lede, extra=""):
    return f'''<section class="phero">
  <div class="glow" aria-hidden="true"><b></b><b></b></div>
  <div class="wrap">
    <div class="ico-big {cls}">{ICONS[ico].replace('width="24" height="24"', 'width="30" height="30"')}</div>
    <h1>{title}</h1>
    <p class="lede">{lede}</p>
    <div class="row"><a class="btn primary" href="contact.html">Start a project</a>{extra}</div>
  </div>
</section>'''

def offer(title, lede, items, tint=False):
    lis = "".join(f'<li class="reveal" style="--d:{i*0.06:.2f}s"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items))
    return f'''<section{' class="tint"' if tint else ''}>
  <div class="wrap">
    <div class="head"><h2 class="reveal">{title}</h2><p class="lede reveal" style="--d:.1s">{lede}</p></div>
    <ul class="offer">{lis}</ul>
  </div>
</section>'''

def teams(key, sector, pro_note, pro, spec_note, spec, fit, tint=True):
    def roles(items):
        return "".join(f'<li class="role"><h3>{t}</h3><p>{d}</p></li>' for t, d in items)
    return f'''<section{' class="tint"' if tint else ''}>
  <div class="wrap teams">
    <div class="head"><h2 class="reveal">Who's behind great {sector}</h2>
      <p class="lede reveal" style="--d:.1s">Here's how the work is split up in the industry: the core team almost every job needs, and the specialists who come in for particular problems.</p></div>
    <div class="switch reveal" role="tablist" aria-label="Team type">
      <span class="pill" aria-hidden="true"></span>
      <button role="tab" id="{key}-tab-pro" aria-controls="{key}-pro" aria-selected="true">Professional team</button>
      <button role="tab" id="{key}-tab-spec" aria-controls="{key}-spec" aria-selected="false" tabindex="-1">Specialist roles</button>
    </div>
    <div class="panel" id="{key}-pro" role="tabpanel" aria-labelledby="{key}-tab-pro">
      <p class="note mute">{pro_note}</p>
      <ul class="roles">{roles(pro)}</ul>
    </div>
    <div class="panel" id="{key}-spec" role="tabpanel" aria-labelledby="{key}-tab-spec" hidden>
      <p class="note mute">{spec_note}</p>
      <ul class="roles">{roles(spec)}</ul>
    </div>
    <div class="tinxy-fit reveal"><i></i><p><strong>Where Tinxy fits.</strong> {fit}</p></div>
  </div>
</section>'''

PROJECTS = [
    dict(cat="web", face="f-gs", url="https://www.gsprivatehire.co.uk/", host="gsprivatehire.co.uk", name="GS Private Hire",
         kind="Website design · Private hire, Castleford",
         text="A clean, modern site for a Castleford private hire firm covering airport, business, event and European transfers, plus a dedicated pet taxi service. Customers can request a quote in one form or tap to call.",
         tags=["Quote request form", "Pet transport pages", "Reviews"], cta="Visit GS Private Hire"),
    dict(cat="web", face="f-luke", url="https://www.luke0tt.co.uk/", host="luke0tt.co.uk", name="Luke0t",
         kind="Website design · Streamer community hub",
         text="The official home for Luke0t's community: streams, videos and a live leaderboard together in one dark, fast-loading hub.",
         tags=["Streams &amp; videos", "Live leaderboard", "Dark theme"], cta="Visit Luke0t"),
    dict(cat="web", face="f-pullen", url="https://www.pullenspins.com/", host="pullenspins.com", name="PullenSpins",
         kind="Website design · UK streamer, looked after monthly",
         text="A high-energy home for UK streamer PullenSpins and his community, hosted on Vercel and kept fresh with regular updates as the channel grows.",
         tags=["Ongoing care", "Vercel hosting", "Fast updates"], cta="Visit PullenSpins"),
    dict(cat="video ideas", face="f-pod", url="https://www.tiktok.com/@podbitesuk", host="tiktok.com/@podbitesuk", name="Pod Bites UK",
         kind="Video editing · Content · My own channel",
         text="My own short-form channel on YouTube Shorts and TikTok, cutting the best moments from podcasts into vertical clips with captions. Built on an automated clipping pipeline I run myself.",
         tags=["Vertical clips", "Captions", "Automated pipeline"], cta="Watch on TikTok"),
]

def project(p, i):
    tags = "".join(f"<li>{t}</li>" for t in p["tags"])
    return f'''<article class="project reveal" data-cat="{p['cat']}">
  <div class="stage"><a class="shot" href="{p['url']}" target="_blank" rel="noopener" aria-label="Open {p['name']}">
    <div class="bar"><i></i><i></i><i></i><b>{p['host']}</b></div>
    <div class="face {p['face']}"><strong>{p['name']}</strong></div>
  </a></div>
  <div class="info">
    <h3>{p['name']}</h3>
    <p class="kind">{p['kind']}</p>
    <p>{p['text']}</p>
    <ul class="tags">{tags}</ul>
    <a class="link" href="{p['url']}" target="_blank" rel="noopener">{p['cta']}</a>
  </div>
</article>'''

# ---------------------------------------------------------------- HOME
words = ["Websites,", "video", "and", "content", "that", "<span class=\"grad-text\" style=\"--i:5\">get&nbsp;noticed.</span>"]
h1 = " ".join(
    f'<span class="w">{w}</span>' if w.startswith("<span") else f'<span class="w"><span style="--i:{i}">{w}</span></span>'
    for i, w in enumerate(words)
)
svc_cards = "".join(
    f'''<a class="svc reveal" style="--d:{i*0.08:.2f}s" href="{h}"><span class="ico {cls}">{ICONS[ico]}</span><h3>{n}</h3><p>{b}.</p><span class="go">Explore {n.lower()} {ARROW}</span></a>'''
    for i, (h, ico, cls, n, b) in enumerate(SERVICES)
)
ticker_items = "".join(f"<span>{t}</span>" for t in ["Website design", "Video editing", "Short-form clips", "Content ideas", "Podcast setups", "Stream setups", "Hosting", "Monthly care"])
home = f'''<div class="wrap">
  <div class="hero">
    <div class="glow" aria-hidden="true"><b></b><b></b></div>
    <h1 aria-label="Websites, video and content that get noticed.">{h1}</h1>
    <div class="intro">
      <p>Tinxy Productions builds websites, edits video, plans content and sets up studios for businesses and creators. One place for everything that gets you seen online.</p>
      <div class="row"><a class="btn primary" href="#services">What I do</a><a class="btn ghost" href="work.html">See my work</a></div>
    </div>
  </div>
  <div class="desk" aria-hidden="true">
    <div class="win w1"><div class="bar"><i></i><i></i><i></i><b>gsprivatehire.co.uk</b></div><div class="face f-gs"><strong>GS Private Hire</strong><div><span></span><span></span><span></span></div></div></div>
    <div class="win w2"><div class="bar"><i></i><i></i><i></i><b>luke0tt.co.uk</b></div><div class="face f-luke"><strong>Luke0t</strong><div><span></span><span></span><span></span></div></div></div>
    <div class="win w3"><div class="bar"><i></i><i></i><i></i><b>pullenspins.com</b></div><div class="face f-pullen"><strong>PullenSpins</strong><div><span></span><span></span><span></span></div></div></div>
  </div>
</div>
<div class="ticker" aria-hidden="true"><div class="track">{ticker_items}</div><div class="track">{ticker_items}</div></div>

<section id="services">
  <div class="wrap">
    <div class="head"><h2 class="reveal">What I do</h2><p class="lede reveal" style="--d:.1s">Four services that work on their own or together. Pick one to see how it works, who's usually involved and what you get.</p></div>
    <div class="services">{svc_cards}</div>
  </div>
</section>

<section class="tint">
  <div class="wrap">
    <div class="head"><h2 class="reveal">Recent work</h2><p class="lede reveal" style="--d:.1s">Live sites and channels, all designed and built from scratch.</p></div>
    {"".join(project(p, i) for i, p in enumerate(PROJECTS[:3]))}
    <p class="reveal" style="margin-top:2rem"><a class="link" href="work.html">See all work</a></p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head"><h2 class="reveal">How it works</h2><p class="lede reveal" style="--d:.1s">One point of contact from the first chat to launch day, and after.</p></div>
    <ol class="steps">
      <li class="reveal"><h3>We talk</h3><p>A quick chat about your business, your audience and what you need.</p></li>
      <li class="reveal" style="--d:.1s"><h3>I plan</h3><p>You get a clear plan: what I'll make, how it'll look and when it's ready.</p></li>
      <li class="reveal" style="--d:.2s"><h3>I make it</h3><p>You see early versions and tell me what to change until it's right.</p></li>
      <li class="reveal" style="--d:.3s"><h3>We launch</h3><p>It goes live, and I'm still here for updates, fixes and what comes next.</p></li>
    </ol>
  </div>
</section>
{cta()}'''
page("index.html", "Tinxy Productions — websites, video and content", "Tinxy Productions builds websites, edits video, plans content and sets up studios for businesses and creators across the UK.", home)

# ---------------------------------------------------------------- VIDEO
editor = '''<section class="tint">
  <div class="wrap">
    <div class="head"><h2 class="reveal">Anatomy of a 30-second clip</h2><p class="lede reveal" style="--d:.1s">Every short that holds attention follows a structure. Press play, or drag along the timeline to step through one.</p></div>
    <div class="editor reveal" id="editor">
      <div class="viewer"><span class="tc">0:00 / 0:30</span><div class="scene"></div><div class="caption"></div></div>
      <div class="controls"><button class="play" aria-label="Play preview"></button><span>Podcast clip edit · 9:16 export</span></div>
      <div class="timeline" tabindex="0" role="slider" aria-label="Timeline, use arrow keys to scrub" aria-valuemin="0" aria-valuemax="30">
        <div class="lane" data-name="Video">
          <span class="clip v" style="left:0;width:17%">Hook</span><span class="clip v" style="left:18%;width:19%">Guest</span><span class="clip v" style="left:38%;width:19%">Zoom</span><span class="clip v" style="left:58%;width:21%">B-roll</span><span class="clip v" style="left:80%;width:20%">Payoff</span>
        </div>
        <div class="lane" data-name="Captions">
          <span class="clip t" style="left:0;width:30%">Captions</span><span class="clip t" style="left:31%;width:34%">Captions</span><span class="clip t" style="left:66%;width:34%">Captions</span>
        </div>
        <div class="lane" data-name="Graphics">
          <span class="clip m" style="left:36%;width:12%">Zoom</span><span class="clip m" style="left:80%;width:20%">Follow CTA</span>
        </div>
        <div class="lane" data-name="Audio">
          <span class="clip a" style="left:0;width:100%"></span>
        </div>
        <span class="playhead" aria-hidden="true"></span>
      </div>
    </div>
    <p class="hint">On a keyboard: focus the timeline, then use the arrow keys to scrub and space to play.</p>
  </div>
</section>'''
video = phero("video", "c-video", "Video editing that keeps people watching.",
              "Short-form clips, YouTube edits and adverts, cut for the platform they're going on. Captions, motion graphics and sound all handled.") + editor + offer(
    "What I edit", "From one-off adverts to a steady stream of clips every week.", [
        ("Short-form clips", "Vertical edits for TikTok, Reels and YouTube Shorts, with captions and a hook in the first two seconds."),
        ("Podcast clipping", "Long episodes turned into a run of shareable shorts. I run my own clip channel, Pod Bites UK."),
        ("YouTube videos", "Full-length edits with pacing, chapters, B-roll and thumbnails that earn the click."),
        ("Adverts and promos", "Short, punchy videos for your website, socials or paid campaigns."),
        ("Stream highlights", "The best moments from your streams, cut and captioned for every platform."),
        ("Captions and graphics", "Animated captions, lower thirds, logos and motion graphics in your brand style."),
    ]) + teams("video", "video",
    "On a typical production, the edit passes through several hands before it's published.", [
        ("Producer", "Owns the brief, budget and deadline, and signs off the final cut."),
        ("Editor", "Builds the story: picks the takes, sets the pace and cuts it together."),
        ("Assistant editor", "Organises footage, syncs audio and prepares everything the editor needs."),
        ("Colourist", "Grades the footage so every shot looks consistent and on-brand."),
        ("Sound mixer", "Cleans dialogue, balances music and adds sound effects."),
        ("Motion designer", "Creates titles, captions, logo animations and on-screen graphics."),
    ],
    "Brought in when a project needs something beyond the core edit.", [
        ("Short-form specialist", "Edits purely for retention on TikTok and Shorts: hooks, loops and pacing."),
        ("VFX artist", "Removes objects, adds effects and composites shots together."),
        ("Thumbnail designer", "Designs the image that decides whether anyone clicks."),
        ("Caption and subtitle specialist", "Accurate subtitles and translations for accessibility and reach."),
        ("Music supervisor", "Finds and licenses music so videos aren't muted or claimed."),
        ("Archive researcher", "Sources and clears stock or archive footage."),
    ],
    "I cover the edit, captions, motion graphics and sound in one place, so you deal with one person instead of a chain of freelancers. If a job needs heavy VFX or licensed music, I'll tell you up front.") + cta("Got footage sitting on a drive?", "Send it over and I'll show you what it could become.")
page("video-editing.html", "Video editing — Tinxy Productions", "Short-form clips, YouTube edits, podcast clipping and adverts, edited by Tinxy Productions.", video)

# ---------------------------------------------------------------- CONTENT IDEAS
gen = '''<section class="tint">
  <div class="wrap">
    <div class="head"><h2 class="reveal">Try the idea generator</h2><p class="lede reveal" style="--d:.1s">Pick your type of business and where you post. These are the kind of ideas I'd start a content plan with.</p></div>
    <div class="gen" id="gen">
      <div class="reveal">
        <fieldset><legend>Your business</legend><div class="opts" id="biz">
          <button data-v="cafe" aria-pressed="true">Café or restaurant</button><button data-v="trades" aria-pressed="false">Trades</button><button data-v="transport" aria-pressed="false">Taxi or transport</button><button data-v="salon" aria-pressed="false">Salon or beauty</button><button data-v="creator" aria-pressed="false">Streamer or creator</button><button data-v="shop" aria-pressed="false">Shop</button>
        </div></fieldset>
        <fieldset><legend>Where you post</legend><div class="opts" id="plat">
          <button data-v="short" aria-pressed="true">TikTok, Reels, Shorts</button><button data-v="youtube" aria-pressed="false">YouTube</button><button data-v="insta" aria-pressed="false">Instagram feed</button>
        </div></fieldset>
        <button class="btn ghost shuffle" id="shuffle">Show me more ideas</button>
      </div>
      <ul class="ideas" id="idea-list" aria-live="polite"></ul>
    </div>
  </div>
</section>'''
content = phero("ideas", "c-ideas", "Content ideas you'll actually want to post.",
                "Never stare at a blank screen again. I plan what to post, why it'll work and how to film it, built around your business and your audience.") + gen + offer(
    "What you get", "A plan you can follow, not a vague list of trends.", [
        ("Monthly content plan", "A calendar of posts with the idea, the hook and the format for each one."),
        ("Hooks and scripts", "The first line written for you, plus a simple script or shot list."),
        ("Platform advice", "What works on TikTok won't always work on YouTube. Each idea is shaped for where it's going."),
        ("Series and formats", "Repeatable formats your audience comes back for, so you're not starting from zero each week."),
        ("Trend checks", "Which trends fit your brand and which to skip."),
        ("Review and tweak", "We look at what performed and adjust the next month's plan."),
    ]) + teams("ideas", "content",
    "Bigger brands have a content team planning, writing and posting every week.", [
        ("Content strategist", "Decides what to say, to whom and why, and sets the plan."),
        ("Creative director", "Keeps every idea on-brand and pushes for work that stands out."),
        ("Copywriter", "Writes the hooks, captions and scripts."),
        ("Social media manager", "Schedules, posts and keeps every channel running."),
        ("Community manager", "Replies to comments and messages and builds a loyal following."),
        ("Analyst", "Tracks what works and feeds it back into the plan."),
    ],
    "Specialists come in for specific channels, campaigns or growth goals.", [
        ("Trend researcher", "Spots trends early and works out which ones suit the brand."),
        ("Platform specialist", "Knows one platform inside out, from TikTok to YouTube."),
        ("UGC creator", "Makes natural, customer-style videos that feel like recommendations."),
        ("Influencer partnerships", "Finds and manages creators to work with."),
        ("Paid social specialist", "Turns the best posts into adverts and manages the budget."),
        ("SEO specialist", "Makes sure content can be found on Google and YouTube search."),
    ],
    "I handle the strategy, ideas, hooks and scripts together, and because I edit video too, every idea is planned with the edit in mind.") + cta("Not sure what to post?", "Tell me about your business and I'll send back a handful of ideas to start with.")
page("content-ideas.html", "Content ideas — Tinxy Productions", "Content plans, hooks and scripts for TikTok, Reels, YouTube and Instagram from Tinxy Productions.", content)

# ---------------------------------------------------------------- WEB
devices = '''<section class="tint">
  <div class="wrap">
    <div class="head"><h2 class="reveal">Looks right on every screen</h2><p class="lede reveal" style="--d:.1s">Most of your visitors are on a phone. Every site I build is designed to work at every size. Switch between them to see.</p></div>
    <div class="devices reveal" id="devices"><button data-v="desktop" aria-pressed="true">Desktop</button><button data-v="tablet" aria-pressed="false">Tablet</button><button data-v="phone" aria-pressed="false">Phone</button></div>
    <div class="preview-stage reveal">
      <div class="frame desktop" id="frame">
        <div class="bar"><i></i><i></i><i></i><b>yourbusiness.co.uk</b></div>
        <div class="mock"><div class="mnav"><b>Your Business</b><span><i></i><i></i><i></i></span></div>
          <div class="mhero"><strong>The best in town, booked in two taps.</strong><em>Book now</em></div>
          <div class="mcards"><div></div><div></div><div></div></div></div>
      </div>
    </div>
  </div>
</section>'''
web_work = f'''<section>
  <div class="wrap">
    <div class="head"><h2 class="reveal">Sites I've built</h2><p class="lede reveal" style="--d:.1s">Live and working for real businesses and creators.</p></div>
    {"".join(project(p, i) for i, p in enumerate(PROJECTS[:3]))}
  </div>
</section>'''
web = phero("web", "c-web", "Websites that bring in work.",
            "Modern, fast-loading sites designed around what your customers need to do: call, book, buy or follow. Built from scratch and looked after once they're live.",
            '<a class="btn ghost" href="#work-list">See sites I\'ve built</a>') + devices + offer(
    "What's included", "Everything you need to get online properly, without having to manage any of it.", [
        ("Custom design", "No templates. Designed around your brand and what your customers are looking for."),
        ("Mobile first", "Built for phones first, then scaled up to tablets and desktops."),
        ("Fast and secure", "Lightweight code, secure hosting and an SSL certificate as standard."),
        ("Found on Google", "Set up for search from day one: titles, descriptions, speed and local SEO."),
        ("Enquiry and booking forms", "Make it easy for people to get in touch, request a quote or book."),
        ("Looked after", "Hosting, updates, fixes and content changes, so the site never goes stale."),
    ]).replace("<section>", '<section id="work-list-offer">', 1) + web_work.replace("<section>", '<section id="work-list">', 1) + teams("web", "websites",
    "An agency website usually passes through a whole team before it goes live.", [
        ("Project manager", "Keeps the job on time and on budget, and is your main contact."),
        ("UX designer", "Plans how people move through the site so they find what they need."),
        ("UI designer", "Designs how every page looks: layout, colour, type and imagery."),
        ("Front-end developer", "Builds the design into a working, responsive website."),
        ("Back-end developer", "Handles forms, bookings, logins and anything that stores data."),
        ("QA tester", "Tests every page on every device before launch."),
    ],
    "Brought in for particular needs or bigger builds.", [
        ("SEO specialist", "Improves rankings with research, content and technical fixes."),
        ("Accessibility specialist", "Makes sure the site works for everyone, including screen reader users."),
        ("Copywriter", "Writes words that explain what you do and get people to act."),
        ("Performance engineer", "Squeezes out every millisecond of load time."),
        ("Security specialist", "Audits and protects sites that handle payments or personal data."),
        ("DevOps engineer", "Sets up hosting, deployments and monitoring."),
    ],
    "I design, build, launch and host your site myself, so the person you talk to is the person doing the work. No hand-offs, and changes happen quickly.", tint=True) + cta("Is your website working for you?", "Whether you have no site or one that's out of date, let's talk about what it could be.")
page("web-design.html", "Website design — Tinxy Productions", "Custom, mobile-first websites designed, built and looked after by Tinxy Productions.", web)

# ---------------------------------------------------------------- PRODUCTION
builder = '''<section class="tint">
  <div class="wrap">
    <div class="head"><h2 class="reveal">Build a setup</h2><p class="lede reveal" style="--d:.1s">Choose what you're making to see a top-down plan of the room and the kit it needs. Hover over the list to find each item.</p></div>
    <div class="opts reveal" id="setups" style="margin-bottom:1.5rem"><button data-v="podcast" aria-pressed="true">Two-person podcast</button><button data-v="talking" aria-pressed="false">Talking head</button><button data-v="product" aria-pressed="false">Product shoot</button><button data-v="stream" aria-pressed="false">Live stream</button></div>
    <div class="builder">
      <div class="plan reveal" id="plan"><svg viewBox="0 0 600 400" role="img" aria-label="Top-down plan of the studio setup"><rect x="8" y="8" width="584" height="384" rx="18" fill="none" stroke="#2C2E45" stroke-width="2" stroke-dasharray="6 8"/></svg></div>
      <ul class="kitlist reveal" id="kitlist" aria-live="polite"></ul>
    </div>
  </div>
</section>'''
prod = phero("prod", "c-prod", "Production setups that look and sound professional.",
             "Podcast studios, streaming rooms and content corners planned, built and tuned, so you can hit record and know it'll look and sound right.") + builder + offer(
    "What I set up", "From a single desk to a full podcast studio.", [
        ("Podcast studios", "Cameras, mics, lighting and a set that makes your clips instantly recognisable."),
        ("Streaming setups", "OBS scenes, overlays, alerts, capture and audio routing that just works."),
        ("Content corners", "A small, permanent space for filming talking-head and short-form videos."),
        ("Lighting", "Soft, flattering light that looks the same every time you film."),
        ("Audio", "The right mics, interfaces and room treatment for clean, clear sound."),
        ("Kit advice", "What to buy, what to skip and what fits your budget."),
    ]) + teams("prod", "productions",
    "On a professional shoot, every part of the picture and sound has someone responsible for it.", [
        ("Producer", "Plans the shoot, books the people and kit, and keeps it on budget."),
        ("Director of photography", "Decides how it looks: framing, lenses and lighting style."),
        ("Camera operator", "Runs the cameras on the day and gets every shot."),
        ("Gaffer", "Leads lighting, placing and shaping every light on set."),
        ("Sound recordist", "Captures clean audio and monitors it throughout."),
        ("Production assistant", "Keeps the set running, from setup to pack-down."),
    ],
    "Specialists join for live shows, bigger sets or technical jobs.", [
        ("Vision mixer", "Switches between cameras live during streams and broadcasts."),
        ("Streaming engineer", "Handles encoders, bitrates and keeping the stream stable."),
        ("Set designer", "Designs and builds the backdrop and the look of the space."),
        ("Grip", "Rigs cameras and lights safely on stands, arms and mounts."),
        ("DIT / data wrangler", "Backs up footage on set so nothing is ever lost."),
        ("Acoustic specialist", "Treats the room to remove echo and outside noise."),
    ],
    "I plan the space, pick the kit and set up cameras, lights, audio and streaming software with you, then show you how to run it yourself.") + cta("Ready to hit record?", "Tell me what you're making and the space you've got, and I'll plan a setup to suit.")
page("production.html", "Production setups — Tinxy Productions", "Podcast studios, streaming setups and content corners planned and set up by Tinxy Productions.", prod)

# ---------------------------------------------------------------- WORK
work = phero("web", "c-web", "Work I'm proud of.", "Websites, channels and content, all live today. Filter by what you're interested in.").replace('<div class="ico-big c-web">', '<div class="ico-big" style="background:var(--grad)">') + f'''<section style="padding-top:2rem">
  <div class="wrap">
    <div class="filters" role="group" aria-label="Filter work"><button data-f="all" aria-pressed="true">All work</button><button data-f="web" aria-pressed="false">Websites</button><button data-f="video" aria-pressed="false">Video</button><button data-f="ideas" aria-pressed="false">Content</button></div>
    {"".join(project(p, i) for i, p in enumerate(PROJECTS))}
  </div>
</section>''' + cta()
page("work.html", "Work — Tinxy Productions", "Websites and video work by Tinxy Productions, including GS Private Hire, Luke0t, PullenSpins and Pod Bites UK.", work)

# ---------------------------------------------------------------- CONTACT
picks = "".join(f'<label><input type="checkbox" name="service" value="{n}"><span>{n}</span></label>' for _, _, _, n, _ in SERVICES)
contact = f'''<section class="phero">
  <div class="glow" aria-hidden="true"><b></b><b></b></div>
  <div class="wrap">
    <h1>Let's make something.</h1>
    <p class="lede">Tell me what you need. I'll reply with ideas and next steps, usually the same day.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap contact-grid">
    <div class="lines reveal">
      <a href="mailto:tinxyproductionsltd@outlook.com"><small>Email</small><strong>tinxyproductionsltd@outlook.com</strong></a>
      <a href="tel:+447518355263"><small>Call or text</small><strong>07518 355263</strong></a>
    </div>
    <form class="enquiry reveal" id="enquiry" style="--d:.1s">
      <label>Your name<input name="name" required autocomplete="name"></label>
      <label>Business or channel name<input name="business" autocomplete="organization"></label>
      <fieldset style="border:0"><legend style="font-weight:700;margin-bottom:.5rem">What can I help with?</legend><div class="pick">{picks}</div></fieldset>
      <label>Tell me about it<textarea name="message" required placeholder="What you do, what you need and any deadlines"></textarea></label>
      <button class="btn primary" type="submit">Send enquiry</button>
      <p class="form-msg" id="form-msg" aria-live="polite"></p>
    </form>
  </div>
</section>'''
page("contact.html", "Contact — Tinxy Productions", "Start a project with Tinxy Productions: websites, video editing, content ideas and production setups.", contact)
print("built")
