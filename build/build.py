"""Builds the static Mel Sims Life Coach site into ../site from the page content below."""
import os

OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))  # the site's top folder

SITE_URL = 'https://843020123.github.io/mel-sims-life-coach/'  # the live web address, ending in / (update if the site moves to its own domain)
EMAIL = 'mel@melsimslifecoach.co.uk'
FORM_ID = 'ecb37558-846d-4c67-8b83-7162196bee08'  # Web3Forms access key: delivers the contact form to Mel's inbox (public by design, not a password)
REVIEWS = ('https://www.google.com/maps/place/Mel+Sims+Life+Coach+%26+ADHD+Coach/@50.8220084,-1.8673177,10z/'
           'data=!4m8!3m7!1s0x89f2b3215b73422b:0xf67d1b613f957b04!8m2!3d50.8224728!4d-1.537684!9m1!1b1!16s%2Fg%2F11vrjhv3qj')
TALK = 'https://youtu.be/2Tt0IizA218'
INSTAGRAM = 'https://www.instagram.com/melsimsadhdandautismcoach/'
FACEBOOK = 'https://www.facebook.com/melsimsadhdandautismcoach'
LINKEDIN = 'https://www.linkedin.com/in/mel-sims/'
TIKTOK = 'https://www.tiktok.com/@melsimsadhdautismcoach'
YOUTUBE = 'https://www.youtube.com/@melsimsadhdandautismcoach'
BBC_STORY = 'https://www.bbc.co.uk/sounds/brand/p0gjkq2m'
ATW = 'https://www.gov.uk/access-to-work/eligibility'

SERVICES = [
    ('adhd-autism-audhd.html', 'ADHD, Autism &amp; AuDHD'),
    ('couples.html', 'Neurodivergent Couples'),
    ('kids.html', 'Neurodivergent Kids'),
    ('menopause.html', 'Menopause &amp; your ND Brain'),
    ('workplace.html', 'Workplace &amp; Access to Work'),
]


MAIL_ICON = '<svg class="mail-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6 9-6"></path></svg>'


def ext(href, text, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a href="{href}"{c} target="_blank" rel="noopener">{text}<span class="visually-hidden"> (opens in a new tab)</span></a>'


def header(current):
    def cur(f):
        return ' aria-current="page"' if f == current else ''
    in_services = any(current == f for f, _ in SERVICES)
    items = ''.join(f'<a href="{f}"{cur(f)}>{t}</a>' for f, t in SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<a class="review-bar" href="{REVIEWS}" target="_blank" rel="noopener"><span class="rb-side" aria-hidden="true">{'<span>★ Reviews</span>' * 8}</span><span class="rb-main"><span class="stars" aria-hidden="true">★★★★★</span> <span><strong>5.0</strong> from 50+ Google reviews</span> <span class="rb-more">Read them →</span></span><span class="rb-side" aria-hidden="true">{'<span>Reviews ★</span>' * 8}</span></a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="images/logo-mel-circle.webp" alt="" width="240" height="240"><span class="brand-text"><strong>Mel Sims</strong><span>ADHD &amp; Autism Coach</span></span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
      <a href="index.html"{cur('index.html')}>Home</a>
      <details class="nav-dropdown">
        <summary{' style="font-weight:700"' if in_services else ''}>Coaching</summary>
        <div class="menu">{items}</div>
      </details>
      <details class="nav-dropdown nav-dropdown--about">
        <summary{' style="font-weight:700"' if current in ('about.html', 'neurodivergence.html', 'the-physical-body.html', 'the-history.html', 'career-ideas.html') else ''}>About</summary>
        <div class="menu"><a href="about.html"{cur('about.html')}>Mel Sims</a><a href="neurodivergence.html"{cur('neurodivergence.html')}>The Emotional Brain</a><a href="the-physical-body.html"{cur('the-physical-body.html')}>The Physical Body</a><a href="the-history.html"{cur('the-history.html')}>The History</a><a href="career-ideas.html"{cur('career-ideas.html')}>Career Ideas</a></div>
      </details>
      <a href="events.html"{cur('events.html')}>Events</a>
      <a href="books.html"{cur('books.html')}>Books</a>
      <a href="pricing.html"{cur('pricing.html')}>Pricing</a>
      <a href="contact.html"{cur('contact.html')}>Contact</a>
      <a class="btn btn--coral" href="contact.html">Book a FREE Discovery Call</a>
    </nav>
    <details class="reading">
      <summary aria-label="Reading settings"><span class="aa" aria-hidden="true">Aa</span><span class="rs-label">Reading settings</span></summary>
      <div class="reading-panel" role="group" aria-label="Reading settings">
        <p class="reading-note">Make this site easier on your brain. Your choices are remembered on this device.</p>
        <label><input type="checkbox" data-pref="big-text"> Larger text</label>
        <label><input type="checkbox" data-pref="spacious"> More space between lines</label>
        <label><input type="checkbox" data-pref="calm"> Calm colours (fewer colours and pictures)</label>
      </div>
    </details>
  </div>
</header>'''


FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="stack-sm">
      <p><strong style="color:var(--ink)">Mel Sims ADHD &amp; Autism Coach</strong> · {ext(INSTAGRAM, "@melsimsadhdandautismcoach")}</p>
      <p>ICF Associate Certified Coach · Lymington, New Forest, Hampshire</p>
      <p><a class="mail-link" href="mailto:{EMAIL}">{MAIL_ICON}{EMAIL}</a></p>
      <p>© 2027 Mel Sims ADHD &amp; Autism Coach. All rights reserved.</p>
      <p><a href="#main">Back to top ↑</a></p>
    </div>
    <div class="social-find">
      <img src="images/logo-mel-circle.webp" alt="Mel's profile picture: her photo in a navy circle" width="240" height="240" loading="lazy">
      <div><p>Find me on social media. Look for this picture</p>
      <nav aria-label="Social media">
      {ext(INSTAGRAM, 'Instagram')}{ext(FACEBOOK, 'Facebook')}{ext(LINKEDIN, 'LinkedIn')}{ext(YOUTUBE, 'YouTube')}{ext(TIKTOK, 'TikTok')}
      </nav></div>
    </div>
  </div>
</footer>'''


def cta(dark=False, title='Not sure where to start?',
        text="Book a free 20-minute call. We'll talk about what's going on and whether Coaching could help."):
    cls = 'cta-band--dark' if dark else 'cta-band--coral'
    btn = 'btn--coral' if dark else 'btn--dark'
    return f'''<section class="section cta-wrap">
  <div class="wrap">
    <div class="cta-band {cls}">
      <img class="avatar" src="images/mel-avatar.jpg" alt="Mel Sims" width="120" height="120" loading="lazy">
      <div class="text stack-sm">
        <h2 style="font-size:clamp(28px,3.2vw,40px)">{title}</h2>
        <p class="{'muted' if dark else ''}" style="font-size:19px">{text}</p>
      </div>
      <a class="btn {btn}" href="contact.html">Book a FREE Discovery Call</a>
    </div>
  </div>
</section>'''


CRUMB = {
    'about.html': 'About Mel', 'neurodivergence.html': 'The Emotional Brain', 'the-physical-body.html': 'The Physical Body', 'the-history.html': 'The History', 'career-ideas.html': 'Career Ideas', 'adhd-autism-audhd.html': 'ADHD, Autism & AuDHD', 'workplace.html': 'Workplace & Access to Work',
    'couples.html': 'Couples Coaching', 'kids.html': 'Neurodivergent Kids', 'events.html': 'Events', 'pricing.html': 'Pricing',
    '404.html': 'Page not found', 'contact.html': 'Contact', 'books.html': 'Books', 'menopause.html': 'Menopause & your ND Brain',
}
SERVICE_FILES = {'adhd-autism-audhd.html', 'workplace.html', 'couples.html', 'kids.html', 'menopause.html'}
SUMMARIES = {
    'the-physical-body.html': ['Some physical conditions are more common in Neurodivergent people', 'More common doesn’t mean certain. You may have none of these', 'I’m a Coach, not a Doctor, so please talk to your GP about symptoms'],
    'events.html': ['Neurodiversity Celebration Week: 15 to 19 March 2027', 'World Autism Acceptance Month: April', 'ADHD Awareness Month: October'],
}



def crumbs(filename):
    if filename == 'index.html':
        return ''
    mid = '<a href="index.html#coaching">Coaching</a><span aria-hidden="true">›</span>' if filename in SERVICE_FILES else ''
    return (f'<nav class="crumbs" aria-label="You are here"><a href="index.html">Home</a><span aria-hidden="true">›</span>'
            f'{mid}<span aria-current="page">{CRUMB[filename].replace("&", "&amp;")}</span></nav>')


def summary_box(filename, body):
    pts = SUMMARIES.get(filename)
    if not pts:
        return ''
    lis = ''.join(f'<li>{p}</li>' for p in pts)
    extra = ''
    label = 'In short'
    photo = ''
    head = f'<div class="in-short-head"><h2>In short</h2></div>'
    if filename == 'events.html':  # talk invitation and buttons sit inside the box, with no heading
        label = 'Book Mel for a talk'
        photo = '<figure class="talk-photo"><img src="images/mel-awareness-talk.jpg" alt="Mel smiling and pointing to a wall of posters for her ADHD Awareness Month talk" width="880" height="959" loading="lazy"><figcaption>My ADHD Awareness Month talk at Forest Arts Centre, New Milton</figcaption></figure>'
        head = '<p class="lead" style="color:var(--ink);font-weight:700">Book me to speak at your organisation, school or college about being Neurodivergent and how it affects us.</p><p style="margin:16px 0 12px;font-weight:700">Key dates to plan a talk around:</p>'
        extra = f"""
    <p style="margin-top:20px">I talk openly about life with ADHD and other ND traits, how we find it harder to regulate emotions, attention and time — and how we can learn strategies and accept ourselves.</p>
    <div class="btn-row" style="margin-top:20px"><a class="btn btn--dark" href="mailto:{EMAIL}?subject=Talk%20enquiry">Email Mel about a talk</a>{ext(TALK, 'Watch a previous talk', 'btn btn--outline')}</div>"""
    return f"""<section class="in-short-wrap"><div class="wrap">
  <aside class="in-short" aria-label="{label}">
    {'<div class="talk-row"><div class="talk-words">' if photo else ''}{head}
    <ul class="ticks">{lis}</ul>{extra}{'</div>' + photo + '</div>' if photo else ''}
  </aside>
</div></section>"""


def page(filename, title, description, body):
    box = summary_box(filename, body)
    if box:
        i = body.index('</section>') + len('</section>')
        body = body[:i] + '\n' + box + body[i:]
    here = lambda f: ' aria-current="page"' if f == filename else ''
    about_links = (f'<nav class="about-links" aria-label="Read more about being Neurodivergent"><span class="ab-label">Read here for more on</span>'
                   f'<a href="neurodivergence.html"{here("neurodivergence.html")}>The Emotional Brain<span class="ab-arrow" aria-hidden="true">&nbsp;→</span></a><a href="the-physical-body.html"{here("the-physical-body.html")}>The Physical Body<span class="ab-arrow" aria-hidden="true">&nbsp;→</span></a><a href="the-history.html"{here("the-history.html")}>The History<span class="ab-arrow" aria-hidden="true">&nbsp;→</span></a><a href="career-ideas.html"{here("career-ideas.html")}>Career Ideas<span class="ab-arrow" aria-hidden="true">&nbsp;→</span></a></nav>')
    body = f'<div class="wrap top-row">{crumbs(filename)}{about_links}</div>\n' + body
    import re as _re
    body = _re.sub(r'\.(\s*)(</h[1-3]>)', r'\1\2', body)
    html = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="A multi-page website for an ADHD, Autism and AuDHD life Coach in Lymington, Hampshire. Visitors read about Coaching for adults, couples, children and workplaces, see pricing, events and client reviews, and book a free discovery call. Calm sage, lilac and coral cards with large readable type.">
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<link rel="icon" type="image/png" href="images/icon-180.png?v=3">
<link rel="apple-touch-icon" href="images/icon-180.png?v=3">
<meta property="og:image" content="{SITE_URL}images/share-banner.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Plus+Jakarta+Sans:wght@500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=80">
<script>try{{var p=JSON.parse(localStorage.getItem("mel-reading")||"{{}}");for(var k in p)if(p[k])document.documentElement.classList.add(k)}}catch(e){{}}</script>
<script src="js/site.js?v=14" defer></script>
</head>
<body>
{header(filename)}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
'''
    with open(os.path.join(OUT, filename), 'w', encoding='utf-8') as f:
        f.write(html)


ICON = {
    'person': '<circle cx="12" cy="8" r="4"></circle><path d="M4 21c0-4 4-7 8-7s8 3 8 7"></path>',
    'case': '<rect x="3" y="7" width="18" height="13" rx="2"></rect><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>',
    'two': '<circle cx="8" cy="9" r="3"></circle><circle cx="16" cy="9" r="3"></circle><path d="M2 20c0-3 3-5 6-5s6 2 6 5M10 20c0-3 3-5 6-5s6 2 6 5"></path>',
    'star': '<path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.5L12 15.6 7.1 18.2 8 12.7 4 8.8 9.5 8z"></path>',
    'moon': '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"></path>',
}


def icon(name):
    return (f'<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


SERVICE_CARDS = f'''<div class="grid5">
  <a class="card card--sage" href="adhd-autism-audhd.html">{icon('person')}<h3>ADHD, Autism &amp; AuDHD</h3><p>One-to-one Coaching for adults and teens — overwhelm, masking, RSD, burnout and self-trust.</p><span class="more">Learn more →</span></a>
  <a class="card card--peach" href="couples.html">{icon('two')}<h3>Neurodivergent Couples</h3><p>When one or both of you are Neurodivergent — understand each other and communicate with less friction.</p><span class="more">Learn more →</span></a>
  <a class="card card--butter" href="kids.html">{icon('star')}<h3>Neurodivergent Kids</h3><p>Gentle Coaching that helps children understand their brilliant brains — from age 9.</p><span class="more">Learn more →</span></a>
  <a class="card card--rose" href="menopause.html">{icon('moon')}<h3>Menopause &amp; your ND Brain</h3><p>When perimenopause makes ADHD and Autistic traits feel harder — overwhelm, brain fog and big emotions.</p><span class="more">Learn more →</span></a>
  <a class="card card--lilac" href="workplace.html">{icon('case')}<h3>Workplace &amp; Access to Work</h3><p>Workplace Strategy Coaching for employees, managers and organisations. Access to Work supplier.</p><span class="more">Learn more →</span></a>
</div>'''

GOOGLE = [
    ('Freddy D.', 'May 2026', 'I began my coaching with Mel shortly after my diagnosis with ADHD, as a 1st year Uni Student - at a time when everything felt so new and overwhelming … Not only did Mel give me such an in depth knowledge of areas of my life that had been holding me back for such a long time - such as people pleasing, rejection sensitivity dysphoria, and my emotional regulation … but also provided me a vast array of actionable techniques and mechanisms to improve these … Over our sessions Mel has transformed so many areas of my life.'),
    ('Tim D.', 'April 2026', 'Mel delivers a very impactful coaching service with the right balance of empathy and challenge to inspire. I got a great deal of clarity through the real life examples and analogies that Mel referenced to put things into context and enable a better understanding of myself, of life and of my ADHD. A warm, friendly, relatable and bloody good egg all round!'),
    ('Alison B.', 'October 2026', 'Mel has been a great help in finding balance for my AuDHD daughter (age 25) and in our relationship together. We have learnt so much and now find ourselves in a much better place and able to understand each other … Highly recommend.'),
    ('S P', 'February 2026', 'Mel is an enthusiastic, intuitive and deeply caring teacher … through radical acceptance, she helped me realise that the key to managing a lot of the challenges in my life were simpler than I thought … I would recommend her to anybody with ADHD or Autism (or both) as the perfect sounding board … she has such crystal clear clarity in the way she looks at things, it can be so refreshing to the ever jumbled mind.'),
    ('Jesamine S.', 'September 2026', 'My other half came back from taking our daughter to her first coaching session and he said it was like magic watching our daughter connect with Mel because their brains were just so similar … she’s come away with more confidence in herself but also ready to begin living her ND life in this NT world.'),
    ('Holly H.', '2025', 'I have been coaching with Mel for about a year now. She is really supportive and helps me understand my ADHD better and supports me with ways to cope. She seems to get me and has some good ideas on how to work through some of my struggles.'),
]
GOOGLE_KIDS = [
    ('Ros B.', 'May 2026', 'My daughter has been seeing Mel for her anxiety and EBSA. She can really relate to Mel and after only 6 sessions feels a lot happier in herself and can function ‘normally’ again. I highly recommend Mel for anyone who is struggling with any aspect of life.'),
    GOOGLE[4],
]
GOOGLE_EVENTS = [
    ('Alison C.', 'May 2026', 'Every time I see Mel, at one of her talks or at a group session, I learn something new … she has done a wonderful job of bringing people together … which has made me feel less alone, trying to navigate my child’s neurodivergent diagnosis … You are guaranteed a warm welcome, and to come away having learnt something new.'),
]
STARS = '<span class="stars" role="img" aria-label="5 out of 5 stars">★★★★★</span>'


def review_cards(items, light=False):
    cls = 'quote quote--light' if light else 'quote'
    return ''.join(
        f'<figure class="{cls}">{STARS}<blockquote><p>“{t}”</p></blockquote>'
        f'<figcaption>{n} · Google review · {d}</figcaption></figure>' for n, d, t in items)


def quotes(light=False):
    return f'<div class="reviews">{review_cards(GOOGLE, light)}</div>'


RATING = (f'<p class="rating"><strong>5.0</strong> {STARS} <span>from 50+ Google reviews</span></p>')


IG_POSTS = [
    ('https://www.instagram.com/reel/DgOFXWBJo8y/', 'Reel', 'Our social battery runs out quickly'),
    ('https://www.instagram.com/p/DgXoMvyFj6W/', 'Post', 'Has years of feeling you aren’t good enough left…'),
    ('https://www.instagram.com/p/Dfg56EqnOjJ/', 'Post', 'PE was a sensory nightmare for me at school…'),
    ('https://www.instagram.com/reel/DeuXVQHu4SA/', 'Reel', 'Want a life where you belong with your differences?'),
    ('https://www.instagram.com/reel/DertMohiK6w/', 'Reel', 'ADHDers are lacking in dopamine…'),
    ('https://www.instagram.com/p/DemRERfFF0m/', 'Post', 'Was the worry worth it? Is it ever?'),
    ('https://www.instagram.com/reel/DeeXplWipJo/', 'Reel', 'If you muster up the courage to say NO…'),
    ('https://www.instagram.com/reel/Dd1qUl2iYPP/', 'Reel', 'Have you always felt like the black sheep?'),
]
IG_ICON = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
           'aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle>'
           '<circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"></circle></svg>')


def instagram():
    tints = ['sage', 'lilac', 'peach', 'butter', 'lilac', 'sage', 'butter', 'peach']
    cards = ''.join(
        f'<a class="ig-card card--{tints[i]}" href="{h}" target="_blank" rel="noopener">'
        f'<span class="ig-top">{IG_ICON}<span>{kind}</span></span>'
        f'<span class="ig-text">{t}</span>'
        f'<span class="more">View on Instagram →<span class="visually-hidden"> (opens in a new tab)</span></span></a>'
        for i, (h, kind, t) in enumerate(IG_POSTS))
    return f"""<section class="section section--white">
  <div class="wrap stack" style="gap:40px">
    <div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:flex-end">
      <div class="stack-sm"><h2>Latest from Instagram</h2><p class="lead">Short, honest posts and reels on life with ADHD and Autism — from @melsimsadhdandautismcoach.</p></div>
      {ext(INSTAGRAM, 'Follow on Instagram', 'btn btn--dark')}
    </div>
    <div class="grid4">{cards}</div>
  </div>
</section>"""


BOOKS = [
    {
        'key': 'women-add', 'title': 'Women with Attention Deficit Disorder', 'subtitle': 'Embrace Your Differences and Transform Your Life',
        'author': 'Sari Solden', 'meta': '1995, revised edition 2005',
        'for': 'Women who have spent years feeling overwhelmed and different',
        'mel': '', 'why': 'The groundbreaking book showing ADHD affects women as much as men, often hidden behind anxiety, overwhelm and disorganisation.',
        'post': '', 'colour': '#8E3B5C', 'accent': '#D2E7F2', 'img': 'images/cover-women-with-add.jpg',
    },
    {
        'key': 'untypical', 'title': 'Untypical', 'subtitle': 'How the world isn’t built for autistic people and what we should all do about it',
        'author': 'Pete Wharmby', 'meta': '2023',
        'for': 'Autistic adults, and anyone who wants to understand them',
        'mel': '', 'why': 'An Autistic former teacher on why everyday life isn’t built for Autistic people, and what should change.',
        'post': '', 'colour': '#7A4E9E', 'accent': '#D2E7F2', 'img': 'images/cover-untypical.jpg',
    },
    {
        'key': 'driven', 'title': 'Driven to Distraction', 'subtitle': 'Recognizing and Coping with Attention Deficit Disorder',
        'author': 'Edward Hallowell &amp; John Ratey', 'meta': '1994, updated 2011',
        'for': 'Adults who think they might have ADHD, or are newly diagnosed',
        'mel': '', 'why': 'The classic book that helped a generation understand adult ADHD and let go of the shame.',
        'post': '', 'colour': '#C05A2E', 'accent': '#F3EDC8', 'img': 'images/cover-driven-to-distraction.jpg',
    },
    {
        'key': 'girl-unmasked', 'title': 'Girl Unmasked', 'subtitle': 'How Uncovering My Autism Saved My Life',
        'author': 'Emily Katy', 'meta': 'Monoray, 2024',
        'for': 'Autistic women and girls, and the people who love them',
        'mel': '', 'why': 'Emily’s honest memoir of growing up feeling different, until she found out at 16 that she is Autistic. It covers some very hard times with mental health, so go gently.',
        'post': '', 'colour': '#2F6B5E', 'accent': '#DCE8E1', 'img': 'images/cover-girl-unmasked.jpg',
    },
    {
        'key': 'rsd', 'title': 'Why Does Everybody Hate Me?', 'subtitle': 'Living and Loving with Rejection Sensitivity Dysphoria',
        'author': 'Alex Partridge', 'meta': 'Sheldon Press, 2026',
        'for': 'Anyone with ADHD who lives with a fear of rejection (RSD)',
        'mel': '', 'why': 'The host of the ADHD Chatter podcast on Rejection Sensitive Dysphoria, with practical steps to rebuild boundaries and confidence.',
        'post': '', 'colour': '#1F4E79', 'accent': '#F3EDC8', 'img': 'images/cover-why-does-everybody-hate-me.jpg',
    },
    {
        'key': 'different-minds', 'title': 'Different Minds', 'subtitle': 'How We Can Help Our Autistic School Children Thrive',
        'author': 'Pete Wharmby', 'meta': 'Vermilion (Penguin), 2026',
        'for': 'Parents, carers and teachers of Autistic children',
        'mel': 'A must read for helping our Autistic school age kids thrive. It is not a tantrum or disobedience but sensory overwhelm, justice sensitivity, RSD or complete shutdown. Please read it for you and them, and share it with a teacher.',
        'why': '',
        'post': 'https://www.instagram.com/reel/DeeQw7ikZCL/', 'colour': 'var(--ink)', 'accent': 'var(--coral)', 'img': 'images/cover-different-minds.jpg',
    },
    {
        'key': 'explaining-audhd', 'title': 'Explaining AuDHD', 'subtitle': 'The Expert-Led Guide to Autism and ADHD Co-concurrence',
        'author': 'Dr Khurram Sadiq', 'meta': '2025',
        'for': 'Anyone who is both Autistic and ADHD, or thinks they might be',
        'mel': '', 'why': 'A consultant psychiatrist explains in plain language what happens when Autism and ADHD overlap, with real-life stories and advice on making sense of a diagnosis.',
        'post': '', 'colour': '#E0A526', 'accent': '#17322D', 'ink': '#17322D', 'img': 'images/cover-explaining-audhd.jpg',
    },
    {
        'key': 'cant-not-wont', 'title': 'Can’t Not Won’t', 'subtitle': 'A Story About a Child Who Couldn’t Go to School',
        'author': 'Eliza Fricker', 'meta': 'Jessica Kingsley, 2023',
        'for': 'Parents of children with PDA or school-attendance struggles',
        'mel': '', 'why': 'A funny, honest illustrated story of a family navigating school avoidance and PDA, and the systems around it.',
        'post': '', 'colour': '#3E7C6B', 'accent': '#F3EDC8', 'img': 'images/cover-cant-not-wont.jpg',
    },
    {
        'key': 'adhd-body-mind', 'title': 'ADHD Body and Mind', 'subtitle': 'A Compassionate Guide to Rewilding Your Nervous System with Neuroscience, Nutrition, and Gut-Brain Health',
        'author': 'Dr Miguel Toribio-Mateas', 'meta': 'Jessica Kingsley, 2026',
        'for': 'Anyone with ADHD who wants to understand how it affects their body as well as their brain',
        'mel': '', 'why': 'A clinical neuroscientist with ADHD explains how the brain, gut and nervous system work together, with kind and flexible ideas to try.',
        'post': '', 'colour': '#1E2B57', 'accent': '#D2E7F2', 'img': 'images/cover-adhd-body-and-mind.jpg',
    },
    {
        'key': 'unmasked', 'title': 'Unmasked', 'subtitle': 'The Ultimate Guide to ADHD, Autism and Neurodivergence',
        'author': 'Ellie Middleton', 'meta': 'Penguin Life, 2023',
        'for': 'Anyone newly diagnosed, wondering if they are Neurodivergent, or supporting someone who is',
        'mel': '', 'why': 'Diagnosed with ADHD and Autism at 24, Ellie mixes her own story with friendly guidance on masking, getting a diagnosis, sensory overload and work.',
        'post': '', 'colour': '#C05A2E', 'accent': '#F3EDC8', 'img': 'images/cover-unmasked.jpg',
    },
]


def bookshop(q):
    from urllib.parse import quote_plus
    return 'https://uk.bookshop.org/search?keywords=' + quote_plus(q.replace('Dr ', ''))


def book_card(b):
    says = (f"<figure class=\"mel-says\"><figcaption>Mel says</figcaption><blockquote><p>“{b['mel']}”</p></blockquote></figure>"
            if b['mel'] else f"<p>{b['why']}</p>")
    links = f"<p>{ext(bookshop(b['title'] + ' ' + b['author'].split(' &amp; ')[0]), 'Find the book →')}</p>"
    if b['post']:
        links += f"<p>{ext(b['post'], 'See Mel’s post →')}</p>"
    if b.get('img'):
        cover = f"<img class=\"book-img\" src=\"{b['img']}\" alt=\"Cover of {b['title']}\" width=\"360\" height=\"560\" loading=\"lazy\">"
    else:
        cover = f"<div class=\"book-cover\" style=\"background:{b['colour']};color:{b.get('ink', '#fff')}\" aria-hidden=\"true\"><span class=\"bc-title\">{b['title']}</span><span class=\"bc-sub\">{b['subtitle']}</span><span class=\"bc-author\" style=\"color:{b['accent']}\">{b['author']}</span></div>"
    return f"""<article class="book">
      {cover}
      <div class="book-body stack-sm">
        <p class="tag" style="align-self:flex-start">Mel’s pick</p>
        <h3>{b['title']}<span class="muted" style="font-weight:500"> by {b['author']}</span></h3>
        <p class="muted" style="font-size:16px">{b['subtitle']} · {b['meta']}</p>
        <p><strong>Good for:</strong> {b['for']}</p>
        {says}
        <div class="btn-row" style="gap:20px;font-weight:700">{links}</div>
      </div>
    </article>"""


def books_section(white=False, only=None, intro='Books Mel recommends to clients, families and anyone curious about Neurodivergence.', heading=True, more=False):
    cls = 'section section--white' if white else 'section'
    cards = ''.join(book_card(b) for b in BOOKS if not only or b['key'] in only)
    pad = '' if heading else ' style="padding-top:0"'
    return f"""<section class="{cls}" id="books"{pad}>
  <div class="wrap stack" style="gap:32px">
    {'<div class="stack-sm"><h2>Mel’s recommended reading</h2><p class="lead">' + intro + '</p></div>' if heading else ''}
    <div class="books">{cards}</div>
    {'<p><a class="btn btn--outline" href="books.html">See all of Mel’s book picks →</a></p>' if more else ''}
    <p class="muted" style="font-size:16px">Links go to Bookshop.org, which supports independent UK bookshops. Mel shares new favourites on {ext(INSTAGRAM, 'Instagram')} first.</p>
  </div>
</section>"""

def old_new(extra=''):
    """Old and new ways of thinking about Neurodivergence. Used on The Emotional Brain and The Physical Body."""
    sv = '<svg width="52" height="52" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    head = sv + '<path d="M18 43v-7h-4c-3 0-4-2-4-5v-4l-4-2 4-7C10 9 17 5 25 5c10 0 17 7 17 16 0 6-3 10-7 13v9"/><path d="M20 20c0-4 3-6 6-6s6 2 6 6-6 4-6 9M26 33v.1"/></svg>'
    body = sv + '<circle cx="24" cy="9" r="5"/><path d="M24 14v17M24 19l-11 7M24 19l11 7M24 31l-7 13M24 31l7 13"/><path d="M6 14c-2 4-2 8 0 12M42 14c2 4 2 8 0 12"/></svg>'
    return f"""<section class="section section--white" id="old-and-new">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm"><h2>Old thinking v New thinking</h2><p class="lead" style="color:var(--ink);font-weight:700">Neurodivergence is in how you think, how you feel and how your body responds.</p></div>
    <div class="grid2 old-new">
      <div class="on-card on-old"><div class="on-head">{head}<div><p>The old way</p><h3>“It's all in your head”</h3></div></div>
        <ul><li><strong>Only looks at behaviour</strong> and social traits, and forgets the body</li><li><strong>Pain and tiredness are brushed off</strong> as “just anxiety”</li><li><strong>Every symptom is treated separately,</strong> by people who don't talk to each other</li></ul></div>
      <div class="on-card on-new"><div class="on-head">{body}<div><p>The new way</p><h3>It's your whole nervous system</h3></div></div>
        <ul><li><strong>Masking and sensory overload</strong> can drain your body as well as your mind</li><li><strong>Long-term stress can show up physically,</strong> and can set off problems like IBS</li><li><strong>Your brain, emotions and body</strong> are looked at together</li></ul></div>
    </div>{extra}
  </div>
</section>

"""


# ---------------- Home ----------------
page('index.html',
     'Mel Sims ADHD &amp; Autism Coach — Lymington, New Forest &amp; online',
     'ADHD Life Coach and ICF Associate Certified Coach for ADHD, Autism and AuDHD, based in Lymington, New Forest, Hampshire, near Dorset. In person or by video, plus Access to Work Workplace Strategy Coaching. Free 20-minute discovery call.',
     f'''<section class="hero">
  <div class="wrap">
    <div class="hero-text hero-lead stack">
      <h1>Coaching for ADHD, Autistic and AuDHD minds<span class="sub">from someone who gets it</span></h1>
      <div class="intro-card">
        <div class="intro-top">
          <img src="images/mel-beach.jpg" alt="Mel Sims smiling on the beach" width="1158" height="992">
          <div><strong>I’m Mel,</strong><p>an ICF Associate Certified Coach and Neurodivergent.</p></div>
        </div>
        <p>As an ADHD Life Coach, I help Neurodivergent people understand themselves and their emotions to live a richer life with more real friends and less overwhelm. In person in Lymington or online.</p>
        <div class="nd-means"><p>Neurodivergent includes:</p><ul><li>ADHD</li><li>Autism</li><li>AuDHD (both)</li><li>Dyslexia</li><li>Dyspraxia</li><li>Dyscalculia</li><li>Tourette’s</li></ul><p>Diagnosed or not, you’re welcome here.</p></div>
      </div>
    </div>
    <div class="hero-media">
      <img src="images/mel-beach.jpg" alt="Mel Sims smiling on the beach" width="1158" height="992">
    </div>
    <div class="hero-text hero-rest stack">
      <div class="btn-row" style="padding-top:8px">
        <a class="btn btn--dark" href="contact.html">Book a FREE Discovery Call</a>
        <a class="btn btn--outline" href="#coaching">Find the right Coaching</a>
      </div>
      <p class="muted" style="font-size:16px">{ext(REVIEWS, '★★★★★ 5-star Google reviews')} · 1,300+ Coaching hours</p>
      <div class="story">
        <p><strong>I want to help other people avoid what I went through: internalising the shame.</strong> Grief and relief will appear when you realise how hard it has been. As a non-judgemental fellow Neurodivergent, I will support you to lose that feeling in the pit of your stomach.</p>
        <p>I have helped hundreds of adults, teens, parents and couples, as well as HR departments, understand how our brains do not have to hijack our happiness and make things hard.</p>
      </div>
      <p class="lead">I was diagnosed with ADHD at 48, during perimenopause and Covid. Until then, I didn’t know that RSD (Rejection Sensitive Dysphoria) was why I had become a people-pleaser, always masking and regularly burning out, from the age of 13.</p>
      <p class="more"><a href="about.html">More about Mel →</a></p>
    </div>
  </div>
</section>

<section class="section section--white" id="coaching">
  <div class="wrap stack" style="gap:40px">
    <div class="stack-sm">
      <h2>Who I work with</h2>
      <p class="lead">Clients from age 9 into their 70s, diagnosed or not. Pick the one that sounds like you.</p>
    </div>
    {SERVICE_CARDS}
  </div>
</section>

<section class="section">
  <div class="wrap stack" style="gap:40px">
    <h2>How it works</h2>
    <div class="grid3">
      <div class="stack-sm"><span class="step-num">1</span><h3>Free 20-minute call</h3><p class="muted">A relaxed chat to see if we're a good fit. No pressure.</p></div>
      <div class="stack-sm"><span class="step-num">2</span><h3>Six sessions, your way</h3><p class="muted">75 or 120 minutes, daytime or evening, in Lymington or on video.</p></div>
      <div class="stack-sm"><span class="step-num">3</span><h3>Emotions first</h3><p class="muted">Understand RSD, masking and overwhelm — and leave with strategies built for your brain.</p></div>
    </div>
  </div>
</section>

<section class="section section--dark" id="reviews">
  <div class="wrap stack" style="gap:40px">
    <div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:flex-end">
      <div class="stack-sm"><h2>What clients say</h2>{RATING}</div>
      <p style="font-weight:700">{ext(REVIEWS, 'Read all reviews on Google →')}</p>
    </div>
    {quotes()}
  </div>
</section>

<section class="section">
  <div class="wrap grid2">
    <div class="card card--sage">
      <p class="eyebrow">Community</p>
      <h3 style="font-size:28px">Monthly support group &amp; art class</h3>
      <p>A friendly Q&amp;A drop-in at Lymington Community Centre, and the Different Minds art group at Spud Art, Sway. All ages, diagnosed or not.</p>
      <p style="font-weight:700;margin-top:8px"><a href="events.html">See events →</a></p>
    </div>
    <div class="card card--lilac">
      <p class="eyebrow">Watch</p>
      <h3 style="font-size:28px">Talks and videos</h3>
      <p>Honest talks about the emotions of being Neurodivergent, plus short videos on unmasking, boundaries and taming the inner critic.</p>
      <div class="btn-row" style="gap:20px;margin-top:8px;font-weight:700"><p>{ext(TALK, 'Watch my talk →')}</p><p>{ext(YOUTUBE, 'YouTube channel →')}</p></div></div>
    </div>
  </div>
</section>

{instagram()}

{cta()}''')

# ---------------- About ----------------
page('about.html', 'About Mel Sims — ADHD &amp; Autism Coach',
     'Mel Sims was diagnosed with ADHD at 48. An ICF Associate Certified Coach with 1,300+ hours of Coaching, she works with all ages, couples and organisations.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="media headshot"><img src="images/mel-portrait.jpg" alt="Mel Sims smiling" width="832" height="1040"></div>
    <div class="text stack">
      <p class="eyebrow muted">About Mel</p>
      <h1>I spent 48 years not knowing why my brain and nervous system worked differently</h1>
      <p class="lead">I was diagnosed with ADHD in 2020, through Right to Choose. My louder Autistic traits mean I can identify as AuDHD.</p>
      <p>I had always felt different — but I was successful and popular, so how could I moan? And what words would even help me explain it? I didn't know anyone else like me, or have anything to read. Thank goodness this can be different nowadays, with Neurodivergent people talking about their experiences.</p>
      <p>I wish I had known years ago, rather than feeling ‘off’, thinking I was useless at life admin and relationships, and hiding my shame. It turns out I was ADHD, with so many great skills, but being in the dark means you only focus on your flaws.</p>
      <p>Perhaps you've tried CBT or counselling and still feel something is missing, or you found it hard to explain how you felt in certain situations. I also wanted someone to tell me about their own experiences, so I didn't feel so weird and isolated.</p>
      <p>Counselling can be really valuable. Coaching is just different: it's more about working towards a goal than going over the past. My goal would have been to have the Inside and Outside me match.</p>
      <p>I'm friendly, warm, direct and intuitive. I help people get to that “oh, that's why” moment a lot sooner, because I have gone through it all myself, so I understand our shame and masking.</p>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap grid4">
    <div class="card card--sage stat"><strong>1,300+</strong><span>hours of Coaching, hundreds of clients</span></div>
    <div class="card card--lilac stat"><strong>ICF</strong><span>Associate Certified Coach — the International Gold Standard in Coaching</span></div>
    <div class="card card--peach stat"><strong>9 – 70</strong><span>years old: I Coach people of all ages</span></div>
    <div class="card card--butter stat"><strong>Access to Work</strong><span>I’m a supplier, so your Coaching could be funded</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>My own story, in short</h2>
      <p class="lead">My own Neurodivergent experience, pre-diagnosis</p>
    </div>
    <div class="grid3">
      <div class="card card--sage story-card">
        <img src="images/mel-school.jpg" alt="Mel as a girl in her red school jumper" width="520" height="650" loading="lazy">
        <div class="stack-sm"><h3>The good girl</h3><p>I was a confident A-grade pupil, always wanting to please my teachers, but sensitive and awkward at friendships. I disliked groups, small talk and shopping, plus I had a high sensory profile. I liked maths and nature, and was a bookworm.</p><p>Like so many Neurodivergent girls, I got bullied, and my first burnout was at 13. The RSD (Rejection Sensitive Dysphoria) feelings were debilitating.</p></div>
      </div>
      <div class="card card--lilac story-card">
        <img src="images/mel-younger.jpg" alt="Mel as a young woman, outdoors in an orange headband" width="520" height="650" loading="lazy">
        <div class="stack-sm"><h3>The party girl</h3><p>It all fell apart at sixth form and university: body image, boy dopamine, open-ended deadlines, life admin difficulties and booze numbing.</p><p>But my saving grace was foreign languages. Thanks to pattern recognition, I learnt quickly and moved to Spain where, still undiagnosed, my Inside and Outside matched for the first time. Like so many Neurodivergent people, I feel safe when I’m travelling.</p></div>
      </div>
      <div class="card card--peach story-card">
        <img src="images/mel-black-and-white.jpg" alt="Mel in a black and white portrait" width="214" height="267" loading="lazy">
        <div class="stack-sm"><h3>The boss</h3><p>I was a media buyer at London ad agencies, then directed an agency group and large teams. On the outside I was the boss. Inside I was masking, exhausted and burning out.</p><p>In my 40s I opened an under-5s barn with a baby in tow, until Covid ended that. I then threw myself into creating a low-alcohol gin brand. Like many Neurodivergent people, I’m a natural entrepreneur.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap split">
    <div class="side"><h2>A few of my favourite things</h2></div>
    <div class="main">
      <ul class="chips" style="gap:12px">
        <li style="background:var(--sage)">Hans Zimmer</li><li style="background:var(--lilac)">Sea swimming</li><li style="background:var(--peach)">Yoga</li><li style="background:var(--butter)">Spinach</li><li style="background:var(--sage)">Custard slices</li><li style="background:var(--lilac)">Green clothes</li><li style="background:var(--peach)">No fuss</li><li style="background:var(--butter)">Authenticity</li><li style="background:var(--sage)">Spanish</li><li style="background:var(--lilac)">Sunshine</li><li style="background:var(--peach)">No shoes</li><li style="background:var(--butter)">Som tum salad</li>
      </ul>
    </div>
  </div>
</section>

<section class="section"><div class="wrap"><a class="strip" href="books.html"><span class="strip-tag">Books</span><span><strong>Mel's recommended reading.</strong> Ten books on ADHD, Autism, RSD and PDA that Mel recommends to clients and families.</span><span class="more">See the books →</span></a></div></section>

{cta(dark=True, title="Let's have a chat", text='20 minutes, free, no pressure. See if we click.')}''')

# ---------------- ADHD / Autism / AuDHD ----------------
page('adhd-autism-audhd.html', 'ADHD, Autism &amp; AuDHD Coach in Hampshire &amp; Dorset — Mel Sims',
     'One-to-one ADHD, Autism and AuDHD Coaching for adults and teenagers, diagnosed or not. In person in Lymington, near the Dorset border, or online, with an ICF Coach who has lived experience.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text text--beside-photo stack">
      <p class="pill">ADHD · Autism · AuDHD Coaching</p>
      <h1>Time to rest now and take the mask off — you are not broken</h1>
      <p class="lead">Coaching someone who is Neurodivergent needs a qualified Coach with first-hand understanding of an ND brain. I've felt the frustration of not knowing why you don't seem like everyone else — so I'm already on your side. I get the language. I see you.</p>
      <div class="btn-row"><a class="btn btn--dark" href="contact.html">Book a FREE Discovery Call</a><a class="btn btn--outline" href="pricing.html">See Pricing</a></div>
    </div>
    <div class="media" style="flex:0 1 420px"><img src="images/mask-off.svg" alt="Drawing of a woman with a calm face, holding the smiling mask she has just taken off" width="600" height="600" style="aspect-ratio:1/1;border-radius:32px"></div>
  </div>
</section>

<section class="section">
  <div class="wrap grid3">
    <div class="card card--sage"><h3>Emotions first</h3><p>We focus on how you feel, so you can thrive — the executive-function stuff gets easier from there.</p></div>
    <div class="card card--lilac"><h3>Aim for the B+</h3><p>“I know I can do this — but at what cost?” Stop aiming for Perfectionism if it causes burnout, overwhelm or meltdowns.</p></div>
    <div class="card card--peach"><h3>Diagnosis optional</h3><p>Diagnosed, waiting, or deciding not to — it doesn't matter to me. I'm focused on helping you feel better and happier.</p></div>
  </div>
</section>

<section class="section section--white ef" id="executive-function">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>What is Executive Function?</h2>
      <p class="lead">It's the set of skills your brain uses to get things done. With ADHD, it can feel like juggling all eight at once.</p>
    </div>
    <div class="ef-grid">
      <ul class="ef-list"><li><span class="ef-ic" style="background:#C8383F"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6v12M15 6v12"/></svg></span><div><h3>Impulse Control</h3><p>Pausing before you speak, spend or say yes</p></div></li><li><span class="ef-ic" style="background:#BF3B74"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19C5 14.500 4 11 4 9a4 4 0 0 1 8-1 4 4 0 0 1 8 1c0 2-1 5.500-8 10z"/></svg></span><div><h3>Emotional Control</h3><p>Riding out big feelings without being swept away</p></div></li><li><span class="ef-ic" style="background:#2A6FA3"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 19c0-8 14-4 14-12M15 10l4-4 3 4M5 19V5"/></svg></span><div><h3>Flexible Thinking</h3><p>Coping when plans suddenly change</p></div></li><li><span class="ef-ic" style="background:#A65F00"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 4h12v11l-5 5H6zM13 20v-5h5M9 9h6"/></svg></span><div><h3>Working Memory</h3><p>Holding on to information while you use it</p></div></li></ul>
      <img class="ef-pic" src="images/executive-function.svg" alt="Drawing of a woman juggling eight coloured balls, one for each Executive Function skill" width="480" height="560" loading="lazy">
      <ul class="ef-list"><li><span class="ef-ic" style="background:#2E7D46"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="2.500"/></svg></span><div><h3>Self-Monitoring</h3><p>Noticing how you’re doing as you go</p></div></li><li><span class="ef-ic" style="background:#6B4A9E"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 6h10M10 12h10M10 18h10M4 5l1.500-1v5M4 13h2l-2 4h2"/></svg></span><div><h3>Planning and Prioritising</h3><p>Working out what matters and what comes first</p></div></li><li><span class="ef-ic" style="background:#1B7F7D"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 5l11 7-11 7z"/></svg></span><div><h3>Getting Started</h3><p>Beginning a task, even a boring one</p></div></li><li><span class="ef-ic" style="background:#33427F"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h16v12H4zM3 4h18v4H3zM10 12h4"/></svg></span><div><h3>Organisation</h3><p>Keeping track of your things, time and thoughts</p></div></li></ul>
    </div>
    <p>Finding some of these hard doesn't mean you're lazy or not trying. We can work out together which ones trip you up, and what helps.</p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="side"><h2>What we do together</h2></div>
    <div class="main stack">
      <p>In our sessions we look at the expectations you live by (are they even yours?), your values, behaviour, interactions and self-beliefs — and what's holding you back from how you'd like to feel. You'll learn self-compassion and stop resisting or over-compensating for who you are.</p>
    </div>
  </div>
</section>

<section class="section section--white" id="dyslexia">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>ADHD and Dyslexia often go together</h2>
      <p class="lead">Maybe you were diagnosed as Dyslexic at school, but now you notice it's not just when you're reading. You lose focus, forget things or feel overwhelmed at other times too, and you're curious if it could be ADHD as well.</p>
      <p>You wouldn't be alone. In studies of children, 25 to 40% of those with ADHD or Dyslexia had the other one too.</p>
    </div>
    <div class="grid3">
      <div class="card card--butter"><h3>What they share</h3><p>Both can mean you need more time to take things in. That says nothing about how clever you are.</p></div>
      <div class="card card--sage"><h3>What's different</h3><p>With Dyslexia, reading and spelling the words can be the hard part. With ADHD, it can be staying focused and remembering what you've just read.</p></div>
      <div class="card card--lilac"><h3>How I can help</h3><p>Years of feeling slow or careless can knock your confidence. We work on how you feel about yourself, so you can stop blaming yourself.</p></div>
    </div>
    <p class="muted">Where this comes from: {ext('https://pmc.ncbi.nlm.nih.gov/articles/PMC2993430', 'research on ADHD and reading difficulties')} and {ext('https://www.additudemag.com/dyslexia-evaluation-adhd-comorbidity-overlap/amp', 'ADDitude on how they overlap')}.</p>
  </div>
</section>

{cta(title='How would you like to feel happier about yourself?', text="Let's arrange a free discovery chat and start making changes.")}''')

# ---------------- Neurodivergence ----------------
page('neurodivergence.html', 'RSD Coach: Rejection Sensitive Dysphoria &amp; The Emotional Brain — Mel Sims',
     'What sets off RSD (Rejection Sensitive Dysphoria), common ADHD, Autism and AuDHD traits, and an interactive feelings wheel, from a UK Coach who gets it.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">The Emotional Brain</p>
      <div class="card stack-sm" style="background:var(--navy);color:#fff">
        <p class="lead" style="color:#fff">Being Neurodivergent affects our entire central nervous system, which includes our brain, and affects our body.</p>
        <p><a href="the-physical-body.html" style="color:#fff;font-weight:700">Read more about The Physical Body →</a></p>
      </div>
      <h1>Does any of this sound familiar?</h1>
      <p class="lead">Traits that can be harmful when they're internalised and not understood.</p>
      <ul class="chips">
        <li style="background:var(--sage)">Being late</li><li style="background:var(--sage)">People pleasing</li><li style="background:var(--sage)">Losing things</li><li style="background:var(--sage)">Avoiding</li><li style="background:var(--sage)">Fretting &amp; dwelling</li><li style="background:var(--sage)">Interrupting</li><li style="background:var(--sage)">Forgetting</li><li style="background:var(--sage)">Procrastinating</li><li style="background:var(--sage)">Ruminating</li><li style="background:var(--sage)">Overreacting</li>
        <li style="background:var(--lilac)">Rejection Sensitive Dysphoria (RSD)</li><li style="background:var(--lilac)">Imposter syndrome</li><li style="background:var(--lilac)">No boundaries</li><li style="background:var(--lilac)">Emotional dysregulation</li><li style="background:var(--lilac)">High alert</li><li style="background:var(--lilac)">Not socialising</li><li style="background:var(--lilac)">Anxiety</li>
      </ul>
    </div>
  </div>
</section>

{old_new()}<section class="section section--white" id="rsd">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>What can set off RSD?</h2>
      <p class="lead">Rejection Sensitive Dysphoria (RSD) is intense emotional pain when you feel rejected or criticised, even if nobody meant it that way.</p>
      <p class="lead">This is no surprise. Many Neurodivergent people grow up in a world built for Neurotypical people, hearing one small criticism after another. These are some common triggers.</p>
    </div>
    <div class="grid3">
      <div class="card card--sage"><svg class="box-art" viewBox="0 0 120 80" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path fill="#fff" d="M50 8h58a6 6 0 0 1 6 6v26a6 6 0 0 1-6 6H72L58 58l2-12h-10a6 6 0 0 1-6-6V14a6 6 0 0 1 6-6z"/><path stroke="#C05A2E" d="M56 32l9-11 9 11 9-11 9 11 9-11"/><circle cx="22" cy="46" r="9" fill="#fff"/><path fill="#fff" d="M6 76c0-10 7-16 16-16s16 6 16 16"/></svg><h3>With other people</h3><ul class="plain-list"><li>Being criticised</li><li>Being teased or bullied</li><li>Being left out</li><li>Arguments and conflict</li></ul></div>
      <div class="card card--lilac"><svg class="box-art" viewBox="0 0 120 80" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="24" cy="32" r="10" fill="#fff"/><path fill="#fff" d="M6 74c0-13 8-21 18-21s18 8 18 21"/><circle cx="96" cy="32" r="10" fill="#fff"/><path fill="#fff" d="M78 74c0-13 8-21 18-21s18 8 18 21"/><path fill="#F08A5D" d="M60 40C52 33 46 28 46 21c0-5 4-8 8-8 3 0 5 2 6 4 1-2 3-4 6-4 4 0 8 3 8 8 0 7-6 12-14 19z"/><path d="M60 17l-4 7 7 4-4 7"/></svg><h3>In relationships</h3><ul class="plain-list"><li>Worrying someone will leave you</li><li>Plans changing, so it feels personal</li><li>Feeling someone disapproves, whether they do or not</li></ul></div>
      <div class="card card--peach"><svg class="box-art" viewBox="28 0 120 80" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path fill="#fff" d="M44 76V64c-9-5-14-14-14-25C30 20 43 6 61 6s31 13 31 30l7 13-8 3v9c0 4-3 6-7 6H74v9"/><path fill="#E7E2F3" d="M48 40a8 8 0 0 1 2-16 12 12 0 0 1 22-1 9 9 0 0 1 3 17z"/><path stroke="#C05A2E" d="M52 48l-3 7M62 48l-3 7M72 48l-3 7"/></svg><h3>Inside your own head</h3><ul class="plain-list"><li>Feeling like you have failed</li><li>Feeling embarrassed</li><li>Feeling misunderstood</li></ul></div>
    </div>
  </div>
</section>

<section class="section" id="feelings-wheel">
  <div class="wrap wheel-grid">
    <div class="wheel-intro stack-sm">
      <h2>Naming what you feel</h2>
      <p>Many ADHD and Autistic people find it hard to put a name to a feeling. It just shows up as “bad”, “overwhelmed” or a meltdown. Being able to name it is the first step to managing it.</p>
      <p>This has a name: <strong>alexithymia</strong>. It doesn't mean you don't have feelings — it means they're harder to recognise and describe, sometimes showing up first as a racing heart, a tight stomach or tiredness. It's common in Autistic and ADHD people, and it's something you can get better at.</p>
    </div>
    <div class="wheel-wrap">
      <div id="wheel"></div>
      <noscript><p>The interactive feelings wheel needs JavaScript switched on.</p></noscript>
    </div>
    <div class="wheel-side stack-sm">
      <div class="wheel-panel" id="wheel-panel" aria-live="polite">
        <h3>Try the feelings wheel</h3>
        <p>Choose the feeling that's closest to how you feel right now — then narrow it down.</p>
      </div>
      <p class="muted" style="font-size:15px">Inspired by Gloria Willcox's Feelings Wheel (1982), with extra feelings that often come up for Neurodivergent people.</p>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap split">
    <div class="side"><h2>In my own words</h2></div>
    <div class="main stack">
      <figure class="quote quote--light" style="background:var(--ground);padding:36px">
        <blockquote><p style="font-size:19px">“I always felt different, so without the words to describe my ADHD, I over-compensated at school, university, work, with friends and in relationships. I burnt out. I was so very tired of masking until I realised I was Neurodiverse at 48. Now I have come home to myself and it feels amazing. I sit with my feelings unmasked. You can too.”</p></blockquote>
        <figcaption>Mel</figcaption>
      </figure>
      <p style="font-weight:700">{ext(TALK, 'Watch my talk on the emotions of being Neurodivergent →')}</p>
    </div>
  </div>
</section>

<section class="section"><div class="wrap"><a class="strip" href="books.html"><span class="strip-tag">Books</span><span><strong>Mel's recommended reading.</strong> Books on ADHD, Autism, RSD and more.</span><span class="more">See the books →</span></a></div></section>

{cta()}''')

# ---------------- The Physical Body ----------------
# Health claims on this page come only from the studies linked in the boxes and in "Where this comes from". Check any new claim before adding it.
page('the-physical-body.html', 'The Physical Body and Neurodivergence — Mel Sims',
     'Pain, sleep, gut problems, migraine, hormones and sensory overload: physical conditions that are more common in Neurodivergent people, with links to the research.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">The Physical Body</p>
      <h1>Being Neurodivergent can affect your body too</h1>
      <p class="lead">ADHD and Autism aren't only about how you think and feel. If you've had lots of separate symptoms over the years, it may help to see them side by side.</p>
    </div>
  </div>
</section>

{old_new()}<section class="section section--white">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>What the research shows</h2>
      <p class="lead">These are more common in people with ADHD, Autistic people, or both. Nobody has found one single cause.</p>
    </div>
    <div class="grid3">
      <div class="card card--sage"><h3>Joints, pain and dizziness</h3><p>Very bendy joints (hypermobility) are more common in Neurodivergent adults. They can come with pain, and with feeling dizzy when you stand up.</p></div>
      <div class="card card--lilac"><h3>Sleep</h3><p>Sleep problems are well documented in adults with ADHD.</p></div>
      <div class="card card--peach"><h3>Gut and digestion</h3><p>Autistic people report more long-term gut conditions than non-Autistic people.</p></div>
      <div class="card card--butter"><h3>Migraine</h3><p>Migraine is more common in Autistic people. There may be a link with ADHD too, but it is less certain.</p></div>
      <div class="card card--sage"><h3>Asthma and skin</h3><p>Asthma is more common in adults with ADHD, and Autistic people report more long-term skin conditions.</p></div>
      <div class="card card--lilac"><h3>Hormones</h3><p>In a UK study, women with ADHD were over three times as likely to have signs of PMDD (severe premenstrual symptoms). <a href="menopause.html">Read about menopause →</a></p></div>
    </div>
  </div>
</section>

<section class="section" id="conditions">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>Conditions you might have heard about</h2>
      <p class="lead">Some of these links have been found in large studies. Others are early research, so we can't be sure yet. Having ADHD or being Autistic doesn't mean you have any of them.</p>
    </div>
    <div class="grid3">
      <div class="card card--sage"><p class="evidence">Larger studies</p><h3>EDS (Ehlers-Danlos syndromes)</h3><p>A group of inherited conditions that affect the tissue supporting your joints, skin and organs. A national study in Sweden found that people with EDS were more likely to have an ADHD or Autism diagnosis.</p><p class="more-link">{ext('https://pmc.ncbi.nlm.nih.gov/articles/PMC4932739', 'See the research →')}</p></div>
      <div class="card card--lilac"><p class="evidence">Larger studies</p><h3>Endometriosis</h3><p>Tissue like the lining of the womb grows in other places, which can be very painful. In a large Swedish study, women with ADHD were more likely to have it.</p><p class="more-link">{ext('https://psychiatryonline.org/doi/10.1176/appi.pn.2020.4b10', 'See the research →')}</p></div>
      <div class="card card--peach"><p class="evidence">Early research</p><h3>Fibromyalgia and ME/CFS</h3><p>Fibromyalgia causes widespread pain. ME/CFS causes extreme tiredness that gets worse after doing things. In a small UK study, adults with conditions like these were far more likely to screen positive for Autism and ADHD.</p><p class="more-link">{ext('https://www.bsms.ac.uk/about/news/2026/new-study-reveals-high-rates-of-likely-undiagnosed-autism-and-adhd-in-people-with-chronic-pain-and-fatigue.aspx', 'See the research →')}</p></div>
      <div class="card card--butter"><p class="evidence">Early research</p><h3>POTS</h3><p>Your heart races when you stand up, and you may feel dizzy or faint. In a small study, people with POTS had more ADHD-type attention difficulties than people without it.</p><p class="more-link">{ext('https://pmc.ncbi.nlm.nih.gov/articles/PMC2758320', 'See the research →')}</p></div>
      <div class="card card--sage"><p class="evidence">Early research</p><h3>Jaw pain and teeth grinding</h3><p>Teeth grinding is often reported in children with ADHD and Autistic children. There is less research on jaw pain in adults.</p><p class="more-link">{ext('https://pubmed.ncbi.nlm.nih.gov/35218239/', 'See the research →')}</p></div>
      <div class="card card--lilac"><p class="evidence">Early research</p><h3>MCAS (mast cell activation syndrome)</h3><p>Your body releases too much of the chemicals behind allergic reactions. It often appears alongside POTS and very bendy joints, but a direct link with ADHD or Autism has not been proven.</p><p class="more-link">{ext('https://pubmed.ncbi.nlm.nih.gov/40352770/', 'See the research →')}</p></div>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>When your senses are overloaded</h2>
      <p class="lead">Many Neurodivergent people take in sights, sounds, smells and touch more strongly. It might look like this.</p>
    </div>
    <div class="grid3">
      <div class="card card--peach"><h3>Sights and sounds</h3><p>Bright lights, clutter, traffic or a noisy office can wear you out.</p></div>
      <div class="card card--butter"><h3>Busy places</h3><p>Supermarkets, trains and parties can quickly become too much.</p></div>
      <div class="card card--sage"><h3>Smells</h3><p>Perfume, cleaning products or food smells can feel unbearable.</p></div>
      <div class="card card--lilac"><h3>Touch and closeness</h3><p>Some touch can feel uncomfortable, even with someone you love.</p></div>
      <div class="card card--peach"><h3>Parenting</h3><p>Constant noise, mess and being climbed on can leave you with nothing left.</p></div>
      <div class="card card--butter"><h3>Tiredness</h3><p>Taking in all that information all day is exhausting.</p></div>
    </div>
  </div>
</section>

<section class="section section--white" id="spoons">
  <div class="wrap">
    <figure class="quote quote--light" style="background:var(--ground);padding:36px">
      <blockquote><p style="font-size:24px;font-weight:700">“I regularly check in on how my spoons are doing, and if I need to slow down or cancel anything.”</p></blockquote>
      <figcaption>Mel</figcaption>
      <p><strong>What are spoons?</strong> They're a way of describing your energy. You start the day with a certain number, and everything you do uses some up. When they're gone, you need to rest.</p>
      <p>The idea comes from Christine Miserandino, writing about life with lupus. She said that healthy people have “the luxury of a life without choices”. {ext('https://butyoudontlooksick.com/articles/written-by-christine/the-spoon-theory/', 'Read her essay, The Spoon Theory&nbsp;→')}</p>
    </figure>
  </div>
</section>

<section class="section">
  <div class="wrap grid2">
    <div class="card card--line">
      <h2 style="font-size:28px">Talking to your GP</h2>
      <p>I'm a Coach, not a Doctor, and this page can't tell you what is causing your symptoms. Please see your GP about anything new, painful or worrying.</p>
      <p>It can help to write all your symptoms in one list, and to say that you're Neurodivergent or think you might be.</p>
      <p>If you need help urgently, call <a href="tel:111">NHS 111</a>. In an emergency, call <a href="tel:999">999</a>.</p>
    </div>
    <div class="card card--line">
      <h2 style="font-size:28px">Where this comes from</h2>
      <ul class="plain-list">
        <li>{ext('https://pubmed.ncbi.nlm.nih.gov/35185636/', 'Brighton and Sussex Medical School: hypermobility, pain and dizziness (2022)')}</li>
        <li>{ext('https://link.springer.com/doi/10.1186/s13229-023-00565-2', 'University of Cambridge: long-term physical conditions in Autistic people (2023)')}</li>
        <li>{ext('https://pubmed.ncbi.nlm.nih.gov/27664125/', 'Review of physical conditions in adults with ADHD')}</li>
        <li>{ext('https://www.qmul.ac.uk/sbbs/news/items/researchers-uncover-link-between-adhd-and-severe-premenstrual-disorder-in-women.html', 'Queen Mary University of London: ADHD and PMDD (2025)')}</li>
        <li>{ext('https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/symptoms/', 'NHS: IBS symptoms and what can set them off, including stress')}</li>
        <li>{ext('https://pmc.ncbi.nlm.nih.gov/articles/PMC9135388', 'Autistic adults report poorer healthcare than others (study of 4,158 people)')}</li>
      </ul>
    </div>
  </div>
</section>

{cta(title='Worn out by it all?', text="Coaching can't treat a physical condition, but it can help with overwhelm, masking and being kinder to yourself. Start with a free 20-minute call.")}''')

# ---------------- The History ----------------
page('the-history.html', 'The History of ADHD, Autism and AuDHD — Mel Sims',
     'A short history of ADHD, Autism and AuDHD: when each was first recognised, how the DSM has changed, and when adults, women and girls were included.',
     f'''<section class="section" id="history">
  <div class="wrap"><div class="history-box stack" style="gap:28px">
    <div class="history-top"><div class="stack-sm"><h1>The History of ADHD and Autism</h1><p class="lead">What we know about ADHD and Autism keeps evolving. These dates show how we are still constantly learning, and how so many of us might have been misdiagnosed with anxiety, depression, OCD or something else entirely.</p></div><img src="images/dsm-shelf.svg" alt="Drawing of six versions of the DSM on a shelf, from a slim book in 1952 to a much bigger one in 2013" width="600" height="440"></div>
    <div class="stack-sm dsm-box"><h3>What is the DSM?</h3>
      <p>DSM stands for the Diagnostic and Statistical Manual of Mental Disorders. It's a book written by the American Psychiatric Association. It lists the signs a Doctor or specialist looks for before they give a diagnosis.</p>
      <p>It's updated as understanding grows, and each new version gets a number. The first was DSM-I in 1952. The one used now is DSM-5, from 2013, with a text update in 2022 called DSM-5-TR.</p>
      <p>In the UK, specialists use the DSM or a similar guide from the World Health Organization, called the ICD.</p></div>
    <ol class="dates">
      <li><div class="tl-when"><p class="tl-year">1952</p><p class="tl-ver">DSM-I</p></div><div><h3>Autism</h3><p>The word Autism appears in the first DSM, but only as part of childhood schizophrenia.</p></div></li>
      <li><div class="tl-when"><p class="tl-year">1968</p><p class="tl-ver">DSM-II</p></div><div><h3>ADHD</h3><p>ADHD first appears, called “Hyperkinetic Reaction of Childhood”. It was all about children who couldn't keep still.</p></div></li>
      <li><p class="tl-year">1970s</p><div><h3>Adults with ADHD</h3><p>The first studies of ADHD in adults. Before this, it was thought that children grew out of it.</p></div></li>
      <li><div class="tl-when"><p class="tl-year">1980</p><p class="tl-ver">DSM-III</p></div><div><h3>Autism and ADHD</h3><p>Autism becomes its own diagnosis, called “Infantile Autism”. ADHD is renamed ADD, with or without hyperactivity.</p></div></li>
      <li><div class="tl-when"><p class="tl-year">1987</p><p class="tl-ver">DSM-III-R</p></div><div><h3>ADHD</h3><p>The name ADHD is used for the first time. The R means this was a revised version of DSM-III.</p></div></li>
      <li><div class="tl-when"><p class="tl-year">1994</p><p class="tl-ver">DSM-IV</p></div><div><h3>Autism and ADHD</h3><p>Asperger's is added. So is the inattentive type of ADHD, and the DSM recognises that adults can have ADHD too.</p></div></li>
      <li><p class="tl-year">1994</p><div><h3>Women and girls with ADHD</h3><p>The first conference on how ADHD differs in girls and women. It showed that girls had been almost completely left out of the research.</p></div></li>
      <li><p class="tl-year">2008</p><div><h3>ADHD in the UK</h3><p>NICE, which advises the NHS, publishes its ADHD guideline, covering adults as well as children.</p></div></li>
      <li><p class="tl-year">2012</p><div><h3>Autistic adults in the UK</h3><p>NICE publishes its guideline on diagnosing and supporting Autistic adults.</p></div></li>
      <li><div class="tl-when"><p class="tl-year">2013</p><p class="tl-ver">DSM-5</p></div><div><h3>The name Asperger's disappears</h3><p>It's taken out of the DSM and becomes part of one Autism spectrum. Some people still use the name for themselves.</p></div></li>
      <li><div class="tl-when"><p class="tl-year">2013</p><p class="tl-ver">DSM-5</p></div><div><h3>Women and girls with Autism</h3><p>DSM-5 says more than ever before about how Autism can differ in girls and women, and that traits can be masked.</p></div></li>
      <li class="tl-now"><div class="tl-when"><p class="tl-year">2013</p><p class="tl-ver">DSM-5</p></div><div><h3>AuDHD</h3><p>For the first time, you can be diagnosed with both Autism and ADHD.</p></div></li>
    </ol>
    <p class="muted">AuDHD is the everyday word for having both. It isn't a separate diagnosis in the DSM.</p>
    <p class="muted">Where this comes from: {ext('https://pmc.ncbi.nlm.nih.gov/articles/PMC5724393', 'history of ADHD')}, {ext('https://blogs.uoregon.edu/autismhistoryproject/?p=211', 'Autism in the DSM')}, {ext('https://pmc.ncbi.nlm.nih.gov/articles/PMC11327143/', 'ADHD in adults')}, {ext('https://www.ldonline.org/getting-started/adhd-basics/adults-adhd', 'first adult ADHD studies')}, {ext('https://www.gu.se/en/gnc/adhd-in-girls-an-historical-review-focusing-on-the-1990s', 'ADHD in girls')}, {ext('https://www.nice.org.uk/cg72', 'NICE 2008')}, {ext('https://www.nice.org.uk/guidance/cg142', 'NICE 2012')}, {ext('https://www.thetransmitter.org/spectrum/evolution-autism-diagnosis-explained/', 'the end of Asperger\'s')}, {ext('https://thetransmitter.org/spectrum/dsm-5-guidance-girls-autism-short-savvy', 'Autism in girls')}, {ext('https://www.simplypsychology.org/late-diagnosis-autism-female.html', 'misdiagnosis in women')} and {ext('https://bps.org.uk/psychologist/times-they-are-changin', 'Autism and ADHD together')}.</p>
  </div></div>
</section>

{cta()}''')

# ---------------- Career Ideas ----------------
page('career-ideas.html', 'Career Ideas for Neurodivergent people — Mel Sims',
     'Neurodivergent skills and career ideas for people with ADHD, Autism, Dyslexia, Dyscalculia and Dyspraxia.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">Career Ideas</p>
      <h1>Neurodivergent Skills and Career Ideas</h1>
      <p class="lead">Our brains come with these real strengths, so I have listed some jobs where we shine.</p>
      <p>These are ideas, not limits. We're all different, so you may see yourself in more than one, or in something that isn't here.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap stack" style="gap:24px">
    <div class="card card--sage career"><div class="stack-sm"><h2>Autism</h2><p>We excel at spotting patterns, focusing deeply on our special interests, and detailed, logical thinking.</p></div>
      <div class="stack-sm"><h3>Career ideas</h3><ul class="chips"><li>Engineering</li><li>Software</li><li>AI and data</li><li>Accounting</li><li>Quality control</li><li>Processes</li><li>Science</li><li>Music</li><li>Professor</li><li>Law</li><li>Vet</li></ul></div></div>
    <div class="card card--peach career"><div class="stack-sm"><h2>ADHD</h2><p>We bring creativity, energetic problem-solving, communication skills and hyperfocus under pressure.</p></div>
      <div class="stack-sm"><h3>Career ideas</h3><ul class="chips"><li>Emergency services</li><li>Marketing</li><li>Creative arts</li><li>Creating with AI</li><li>Chef</li><li>Entrepreneur</li><li>City work</li><li>Design</li><li>Music</li><li>Acting</li></ul></div></div>
    <div class="card card--butter career"><div class="stack-sm"><h2>Dyslexia</h2><p>We often excel at visual thinking, spatial reasoning and seeing the whole problem in new ways.</p></div>
      <div class="stack-sm"><h3>Career ideas</h3><ul class="chips"><li>Architecture</li><li>Science</li><li>Police</li><li>Space, such as NASA</li><li>Intelligence, such as MI5</li><li>Many of the ADHD ideas too</li></ul></div></div>
    <div class="card card--lilac career"><div class="stack-sm"><h2>Dyscalculia</h2><p>We often excel at big picture thinking, rather than numbers and step-by-step order, so we find new ways to solve problems.</p></div>
      <div class="stack-sm"><h3>Career ideas</h3><ul class="chips"><li>Creative work</li><li>Writing</li><li>Design</li><li>Interior design</li><li>Fashion</li><li>Photography</li><li>Teaching</li><li>Therapy</li><li>Trades</li></ul></div></div>
    <div class="card card--sage career"><div class="stack-sm"><h2>Dyspraxia</h2><p>We often have strong strategic thinking and high resilience, adapting to challenges with creative solutions.</p></div>
      <div class="stack-sm"><h3>Career ideas</h3><ul class="chips"><li>Computer programming</li><li>Journalism</li><li>Project management</li><li>Counselling</li><li>Teaching</li><li>Management consulting</li></ul></div></div>
  </div>
</section>

{cta(title='Not sure what suits you?', text="Let's talk about your strengths and what you enjoy. Start with a free discovery call.")}''')

# ---------------- Workplace ----------------
page('workplace.html', 'Workplace &amp; Access to Work Coaching — Mel Sims',
     'Neurodiversity Coaching and training for employers, managers and employees, including Access to Work Workplace Strategy Coaching.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">Corporate · Access to Work</p>
      <h1>Help Neurodivergent talent thrive — not quietly burn out.</h1>
      <p class="lead">Around 1 in 5 adults is thought to be Neurodivergent, so most teams include ND people — whether anyone knows it or not. The Equality Act 2010 means reasonable adjustments are often a legal duty once managers are aware of Neurodivergent struggles.</p>
      <div class="btn-row"><a class="btn btn--dark" href="mailto:{EMAIL}?subject=Workplace%20coaching%20enquiry">Email Mel about your team</a>{ext(ATW, 'Check Access to Work eligibility', 'btn btn--outline')}</div>
    </div>
    <div class="media" style="flex:0 1 300px"><img src="images/access-to-work.jpeg" alt="Access to Work — making work possible" width="300" height="300" style="aspect-ratio:1/1;border-radius:24px"></div>
  </div>
  <div class="wrap" style="display:block;padding-top:0">
    <div class="card beat-quote">
      <div class="stack-sm">
        <h2>I will beat any quote you show me</h2>
        <p>Been awarded Access to Work funding? Send me the quote you've been given and I'll beat it.</p>
        <p style="font-size:16px;color:var(--on-navy-muted)">For like-for-like Coaching, with a written quote.</p>
      </div>
      <a class="btn btn--coral" href="mailto:{EMAIL}?subject=Access%20to%20Work%20quote">Send me your quote</a>
    </div>
  </div>
</section>

<section class="section in-news">
  <div class="wrap split">
    <figure class="news-card">
      <p class="news-tag">In the news · March 2026</p>
      <blockquote><p>“Lidl worker <span class="news-ring">unfairly dismissed</span> with ADHD awarded £45k”</p></blockquote>
      <figcaption>Headline from {ext('https://www.personneltoday.com/hr/adhd-tribunal-lidl-toghill-rejection-sensitivity/', 'Personnel Today')}</figcaption>
    </figure>
    <div class="main stack-sm">
      <h2>Not understanding ADHD can be costly</h2>
      <p>A deputy store manager with ADHD and rejection sensitivity lost his job. In his disciplinary meeting, his bosses thought he wasn't sorry.</p>
      <p>The employment tribunal said they hadn't fully understood how his ADHD affected him. It also found they should have made {ext('https://insights.devonshires.com/post/102n1mu/employment-pensions-blog-insights-from-toghill-v-lidl-great-britain-ltd', 'reasonable adjustments')}, such as offering breaks.</p>
      <p><strong>This is what I help managers to spot.</strong> I can train your team to understand RSD (Rejection Sensitive Dysphoria) and have difficult conversations more kindly.</p>
    </div>
  </div>
</section>

<section class="section trib" id="tribunals">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>Tribunal cases have almost doubled</h2>
      <p class="lead">More people are being diagnosed and know their rights. Many managers haven't been shown how to help.</p>
    </div>
    <div class="trib-grid">
      <div class="trib-chart">
        <h3>Neurodivergent employment tribunal cases</h3>
        <div class="tb-row"><span class="tb-year">2020</span><span class="tb-track"><span class="tb-bar tb-bar--old" style="width:51.3%">265</span></span></div>
        <div class="tb-row"><span class="tb-year">2025</span><span class="tb-track"><span class="tb-bar" style="width:100%">517</span></span></div>
        <p>That's a rise of about 95% in five years. Autism and ADHD are now the most common conditions.</p>
      </div>
      <ul class="trib-stats">
        <li><strong>6.5%</strong><span>of HR and compliance professionals say their managers are very confident talking about adjustments</span></li>
        <li><strong>39%</strong><span>of organisations have given any Neurodiversity training</span></li>
        <li><strong>£8,500</strong><span>is the average legal cost of defending one case, before any payout</span></li>
      </ul>
    </div>
    <div class="trib-foot">
      <p><strong>Would your Neurodivergent staff feel safe asking you for help?</strong> If you're not sure, let's talk.</p>
      <a class="btn btn--coral" href="mailto:{EMAIL}?subject=Training%20for%20our%20managers">Ask about manager training</a>
    </div>
    <p class="trib-src">Where this comes from: {ext('https://www.irwinmitchell.com/news-and-insights/newsandmedia/2026/feb/employment-tribunal-cases-linked-to-neurodiversity-almost-double-in-five-years', 'Irwin Mitchell, February 2026')} (tribunal cases), and a VinciWorks survey of 495 workplace professionals, reported by {ext('https://www.legalfutures.co.uk/associate-news/35-of-managers-lack-confidence-on-neurodiversity-adjustments-as-tribunal-cases-hit-five-year-high', 'Legal Futures')} and {ext('https://makeadifference.media/mental/managers-lack-confidence-on-neurodiversity-as-tribunal-risk-rises/', 'Make A Difference')}, April 2026.</p>
  </div>
</section>

<section class="section section--white">
  <div class="wrap split">
    <div class="side stack-sm"><h2>Simple adjustments that cost little or nothing</h2><p class="muted">Small changes can remove daily barriers for staff with ADHD, Autism, dyslexia, dyspraxia, Tourette's and more.</p><img src="images/busy-brain.svg?v=2" alt="Drawing of a person at a laptop with a busy cloud of thoughts above their head" width="600" height="600" loading="lazy" style="width:100%;max-width:240px;height:auto;border-radius:28px;margin-top:12px"></div>
    <div class="main grid2" style="align-content:start">
      <div class="card card--sage"><h3>Predictable hours</h3><p>Plan regular shifts in advance and make sure breaks are taken. Shorter shifts can help too.</p></div>
      <div class="card card--lilac"><h3>Protected focus time</h3><p>Block out quiet time each day, with no meetings, calls or messages.</p></div>
      <div class="card card--peach"><h3>Clear communication</h3><p>Follow up chats in writing, with short bullet points, priorities and deadlines.</p></div>
      <div class="card card--butter"><h3>Sensory comfort</h3><p>Ask what helps with noise, light, smells, temperature and where people sit.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap grid3">
    <div class="card card--butter card--edged"><p class="eyebrow">For Managers &amp; Teams</p><h3>Online Seminar Training</h3><p>How a Neurodivergent brain works, and how to get the best from ND colleagues.</p></div>
    <div class="card card--lilac card--edged"><p class="eyebrow">For Employees</p><h3>Workplace Strategy Coaching</h3><p>One-to-one Coaching, often funded through Access to Work or training budgets.</p></div>
    <div class="card card--peach card--edged"><p class="eyebrow">Together</p><h3>Co-Coaching</h3><p>Sessions with the employee and their line manager, so the working situation improves for both.</p></div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap split">
    <div class="side"><h2>About Access to Work</h2></div>
    <div class="main stack">
      <p>Access to Work is a UK government programme that funds support for people with a disability or health condition to start or stay in work. A grant won't affect other benefits and doesn't need paying back. Your employer may need to pay some costs upfront and claim them back.</p>
      <p>If you've already received Access to Work funding, <strong>I will beat any like-for-like quote you show me</strong>. I currently support staff through Access to Work in large media corporations.</p>
      <p style="font-weight:700">{ext(ATW, 'Check eligibility on GOV.UK →')}</p>
    </div>
  </div>
</section>

{cta(dark=True, title='Let\'s talk about your organisation', text='I bring first-hand experience of the corporate world of London ad agencies — undiagnosed. Email me with your requirements and we can talk about how it could work.')}''')

# ---------------- Couples ----------------
page('couples.html', 'ADHD &amp; Neurodivergent Couples Coaching, Hampshire &amp; Dorset — Mel Sims',
     'Coaching for couples where one or both partners are Neurodivergent — ADHD, Autism or AuDHD. In person in Lymington or by video.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">Neurodivergent Couples Coaching</p>
      <h1>Understand each other's brains — and argue less about them.</h1>
      <p class="lead">For couples where one or both of you are Neurodivergent. Together we look at how ADHD, Autism or AuDHD shows up in your relationship, so you can communicate with less friction and more compassion.</p>
      <div class="btn-row"><a class="btn btn--dark" href="contact.html">Book a FREE Discovery Call</a></div>
    </div>
    <div class="media" style="flex:0 1 420px"><img src="images/couples-heart.svg?v=2" alt="Drawing of two people’s hands holding one red heart together" width="600" height="600" style="aspect-ratio:1/1;border-radius:32px"></div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm"><h2>Do these sound familiar?</h2><p class="lead">There's no blame here. It's a non-judgemental space for both of you, Neurodivergent and Neurotypical alike.</p></div>
    <div class="grid3">
      <div class="card card--sage"><h3>Criticising</h3><p>With RSD, a small comment can feel like a big attack. We look at what was meant, what was heard and how to say it more kindly, avoiding the Drama Triangle.</p></div>
      <div class="card card--lilac"><h3>Correcting</h3><p>Being put right all day is exhausting. So is always being the one who reminds. We find ways to share the load, so nobody feels like the parent or the child.</p></div>
      <div class="card card--peach"><h3>Shutting down</h3><p>Going quiet can look like not caring, when it may be overwhelm or a flat social battery. We agree how to ask for a break, count your <a href="the-physical-body.html#spoons">spoons</a> and regroup later.</p></div>
    </div>
  </div>
</section>

{cta(title='Start with a free chat', text='Tell me a little about your situation and we\'ll see whether couples Coaching could help.')}''')

# ---------------- Kids ----------------
page('kids.html', 'ADHD Coach for Kids and Teens, Hampshire &amp; Dorset — Mel Sims',
     'Gentle ADHD Coaching that helps Neurodivergent children understand their emotions and their brains, plus support for parents and schools. In person in Lymington or online.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">Helping your son or daughter</p>
      <h1>Less chaos, more confidence — for your child and for you.</h1>
      <p class="lead">Children are happier when they feel comfortable with who they are and understand their emotions. I help them build self-compassion, positive self-esteem and healthy boundaries around others.</p>
      <p class="lead">Positive parenting matters too, as the apple doesn't fall far from the tree. If you were criticised as a child, you might be passing it on without knowing. Together, we can help you and your child be free of this pattern.</p>
      <div class="btn-row"><a class="btn btn--dark" href="contact.html">Book a FREE Discovery Call</a><a class="btn btn--outline" href="pricing.html">See Pricing</a></div>
    </div>
    <div class="media" style="flex:0 1 420px"><img src="images/kids-thoughts.svg?v=2" alt="Drawing of a child with swirling thoughts around them: too loud, why, wait, not fair, I’m stuck, maybe" width="600" height="600" style="aspect-ratio:1/1;border-radius:32px"></div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm"><h2>Does this sound like your child?</h2><p class="lead" style="color:var(--ink);font-weight:700">Or maybe you, when you were little?</p></div>
      <div class="card card--sage">
      <ul class="ticks" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:12px 32px">
        <li><strong>Uncomfortable with change:</strong> very unsettled by small changes, such as plans, food, new people or places</li>
        <li><strong>PDA (Persistent Drive for Autonomy):</strong> hates being told what to do, and says “No” to everything when asked</li>
        <li>Few friends, or overlooked when it comes to parties and social events</li>
        <li>Can't focus at school, or often in trouble because of big emotions — without understanding what went wrong</li>
        <li><strong>RSD (Rejection Sensitive Dysphoria):</strong> struggles with criticism, so tries to avoid it through perfectionism, people pleasing or giving up early</li>
        <li>A daughter who seems dreamy, well behaved and bright, but can't regulate her emotions — ND girls often go under the radar</li>
      </ul>
      <p style="font-weight:700;margin-top:8px">Please note, I don't coach children to sit still, stop fidgeting or keep tidier rooms.</p>
      </div>
  </div>
</section>

<section class="section" id="dyslexia-or-adhd">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>Is it Dyslexia, ADHD or both?</h2>
      <p class="lead">ADHD is sometimes missed when a child is Dyslexic. One clue is when your child zones out.</p>
    </div>
    <div class="grid2">
      <div class="card card--butter stack-sm"><h3>Leans more towards Dyslexia</h3><p>They mostly zone out during reading or writing, especially when there are lots of words on the page.</p></div>
      <div class="card card--lilac stack-sm"><h3>Leans more towards ADHD</h3><p>They zone out at other times too, such as in conversations, doing chores or even when playing.</p></div>
    </div>
    <p>It can be both, as they often go together. This is only a clue, not a diagnosis, so speak to your child's school or Doctor if you're wondering.</p>
    <p class="muted">Where this comes from: {ext('https://www.additudemag.com/dyslexia-evaluation-adhd-comorbidity-overlap/amp', 'ADDitude on ADHD and Dyslexia')} and {ext('https://www.readingrockets.org/helping-all-readers/neurodiversity-and-children-learning-differences/adhd', 'Reading Rockets on ADHD')}.</p>
  </div>
</section>

<section class="section section--white">
  <div class="wrap stack" style="gap:32px">
    <div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:flex-end"><h2>What Parents Say</h2>{RATING}</div>
    <div class="grid3">{review_cards([GOOGLE_KIDS[0]], light=True).replace('class="quote quote--light"', 'class="quote quote--light" style="background:var(--butter)"')}{review_cards([GOOGLE_KIDS[1]], light=True).replace('class="quote quote--light"', 'class="quote quote--light" style="background:var(--lilac)"')}{review_cards([GOOGLE[2]], light=True).replace('class="quote quote--light"', 'class="quote quote--light" style="background:var(--peach)"')}</div>
  </div>
</section>

<section class="section">
  <div class="wrap grid3">
    <div class="card card--sage"><h3>1:1 Coaching</h3><p>I help your child understand their emotions, including RSD, when criticism or feeling left out hurts intensely. <a href="contact.html">Tell me about your child</a> and what you'd like to change.</p></div>
    <div class="card card--lilac"><h3>For Parents</h3><p>Neurodivergence often runs in families, so you may recognise yourself too. Learn how to spot RSD, talk about emotions, unmask in front of your child and show them self-compassion.</p></div>
    <div class="card card--peach"><h3>For Schools</h3><p>Sessions for pupils, parents or staff on RSD, self-esteem, perfectionism, masking and imposter syndrome.</p></div>
  </div>
</section>

<section class="section"><div class="wrap"><a class="strip" href="books.html"><span class="strip-tag">Books</span><span><strong>Books for Parents.</strong> Mel's picks include Different Minds and Can't Not Won't.</span><span class="more">See the books →</span></a></div></section>

{cta(title='Parenting can be exhausting work', text='Let 1:1 Coaching make it easier for everyone. Start with a free discovery call.')}''')


# ---------------- Menopause ----------------
NHS_MENO = 'https://www.nhs.uk/conditions/menopause/'
ADHD_FOUNDATION = 'https://www.adhdfoundation.org.uk/assets/resources/adhd-and-the-perimenopause.pdf'
BPS = 'https://bps.org.uk/research-digest/autistic-people-face-additional-menopause-challenges'
BU = 'https://bournemouth.ac.uk/news/2026-10-28/autistic-women-experience-more-severe-menopausal-symptoms-study-confirms'
KCL = 'https://www.kcl.ac.uk/news/menopausal-difficulties-increase-in-line-with-the-severity-of-adhd-symptoms'
NEWSON = 'https://www.drlouisenewson.co.uk/knowledge/adhd-and-hormones-in-women'

page('menopause.html', 'Perimenopause, Menopause &amp; ADHD / Autism Coaching — Mel Sims',
     'Coaching for Neurodivergent women in perimenopause and menopause. Why ADHD and Autistic traits can feel harder in midlife, and how Coaching can help alongside medical care.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">Perimenopause · Menopause · ADHD · Autism</p>
      <h1>When the coping strategies that always worked suddenly stop</h1>
      <p class="lead">Many women only discover they're Neurodivergent in midlife. Life can suddenly feel much harder, with brain fog, overwhelm, big emotions and burnout.</p>
      <p class="lead">As oestrogen drops, dopamine can too. That affects your Executive Functioning, so Memory, Organisation, Prioritising and Time Management can all become harder.</p>
      <p class="lead"><strong>You're not imagining it, and you're not failing.</strong></p>
      <div class="btn-row"><a class="btn btn--dark" href="contact.html">Book a FREE Discovery Call</a><a class="btn btn--outline" href="pricing.html">See Pricing</a></div>
    </div>
    <div class="media" style="flex:0 1 420px"><img src="images/menopause-whirl.svg" alt="Drawing of a midlife woman with her hand to her forehead, surrounded by a clock, calendar, keys, clouds, a moon and a flame" width="600" height="600" style="aspect-ratio:1/1;border-radius:32px"></div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm"><h2>Why it can feel harder now</h2><p class="muted">In plain words, from current research.</p></div>
    <div class="grid3">
      <div class="card card--sage"><h3>Oestrogen and dopamine are linked</h3><p>Oestrogen helps your brain use dopamine, which drives focus, motivation and mood. As it drops, ADHD traits like overwhelm and RSD can feel stronger.</p></div>
      <div class="card card--lilac"><h3>Many women are only diagnosed now</h3><p>ADHD and Autism were missed in a lot of girls. Finding out in your 40s or 50s can bring relief, and grief too.</p></div>
      <div class="card card--peach"><h3>Autistic traits can intensify</h3><p>Sensory overload, big emotions and burnout can all feel stronger. Menopause symptoms are often more severe too.</p></div>
    </div>
    <p class="muted" style="font-size:16px">Everyone is different, and the research is still young.</p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="side stack-sm"><h2>Does any of this sound familiar?</h2></div>
    <div class="main">
      <ul class="chips">
        <li style="background:var(--sage)">Brain fog</li><li style="background:var(--sage)">Losing words mid-sentence</li><li style="background:var(--sage)">Forgetting everything</li><li style="background:var(--sage)">Systems that used to work have stopped</li>
        <li style="background:var(--lilac)">Rage and irritability</li><li style="background:var(--lilac)">Feeling “not myself”</li><li style="background:var(--lilac)">Anxiety and low mood</li><li style="background:var(--lilac)">RSD feels louder</li>
        <li style="background:var(--peach)">Noise, light and clothes are too much</li><li style="background:var(--peach)">Poor sleep</li><li style="background:var(--peach)">Burnout</li><li style="background:var(--peach)">Wondering “am I Neurodivergent?”</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap stack" style="gap:40px">
    <h2>How Coaching helps</h2>
    <div class="grid2">
      <div class="card card--line"><h3>Make sense of what's happening</h3><p>Untangle what's ADHD, what's Autism, what's hormones and what's life — so you can stop blaming yourself.</p></div>
      <div class="card card--line"><h3>Emotions first</h3><p>Tools for overwhelm, rage, RSD and the inner critic, and permission to aim for a B+ instead of burning out.</p></div>
      <div class="card card--line"><h3>New strategies for a changing brain</h3><p>When old routines stop working, we build new ones that fit how your brain works now — with less masking.</p></div>
      <div class="card card--line"><h3>Get heard by your GP and employer</h3><p>Prepare for appointments by noting symptoms and questions, and explore workplace adjustments, including Access to Work.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="side stack-sm"><h2>Coaching alongside medical care</h2></div>
    <div class="main stack">
      <p>I'm a Coach, not a Doctor. Treatments such as HRT and ADHD medication are for your GP or a menopause specialist to discuss with you, and many women find the two work best together with practical and emotional support.</p>
      <ul class="ticks">
        <li>{ext(NHS_MENO, 'NHS: menopause')}</li>
        <li>{ext(ADHD_FOUNDATION, 'ADHD Foundation: ADHD and the perimenopause (guide)')}</li>
      </ul>
      <div class="card card--butter"><p><strong>If you're struggling to cope or to keep yourself safe,</strong> please speak to your GP, call NHS 111, or call Samaritans free on 116 123, any time.</p></div>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap stack-sm">
    <h2 style="font-size:24px">Research on this page</h2>
    <ul class="ticks" style="font-size:16px">
      <li>{ext(NEWSON, 'Dr Louise Newson: ADHD and hormones in women')}</li>
      <li>{ext(BPS, 'British Psychological Society: autistic people face additional menopause challenges')}</li>
      <li>{ext(BU, 'Bournemouth University: autistic women experience more severe menopausal symptoms (2026)')}</li>
      <li>{ext(KCL, "King's College London: menopause and ADHD symptoms")}</li>
    </ul>
  </div>
</section>

{cta(dark=True, title='You don\'t have to work this out alone', text='Six sessions, in Lymington or on video, with a Coach who was diagnosed with ADHD at 48. Start with a free 20-minute call.')}''')


# ---------------- Books ----------------
page('books.html', 'Recommended Books on ADHD, Autism, RSD &amp; PDA — Mel Sims',
     'Books Mel Sims recommends on ADHD, Autism, AuDHD, rejection sensitivity (RSD), PDA and supporting Neurodivergent children.',
     f"""<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">Mel’s recommended reading</p>
      <h1>Books that help Neurodivergent brains make sense</h1>
      <p class="lead">The books Mel recommends to clients, parents and anyone wondering “is this me?” — on ADHD, Autism, rejection sensitivity and PDA. Not sure where to start? Ask Mel on your free call.</p>
    </div>
  </div>
</section>
{books_section(heading=False)}
{cta(title='Want to talk it through?', text='Books are a great start. Coaching helps you put it into practice. Book a free 20-minute call.')}""")

# ---------------- Events ----------------
page('events.html', 'Events — Neurodivergent Support Groups in Lymington &amp; Sway',
     'Monthly Neurodivergent Q&amp;A support group in Lymington and the Different Minds art group in Sway. All ages, diagnosed or not.',
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="text stack">
      <p class="pill">Events &amp; Community</p>
      <h1>Non-judgemental spaces for all ages.</h1>
      <p class="lead">Curious about Neurodiversity — for yourself, your child, your partner, your students or your staff? Come along. Diagnosed or undiagnosed, we share information and grow together.</p>
    </div>
    <div class="media" style="flex:0 1 340px"><img src="images/bbc-solent-nominated.jpg" alt="Nominated — BBC Radio Solent Make a Difference Awards" width="1024" height="1024" style="aspect-ratio:1/1;border-radius:24px"></div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap grid2">
    <figure class="poster">
      <a href="images/poster-support-group.jpg?v=2" aria-label="Open the Neurodivergent Community Group poster full size"><img src="images/poster-support-group.jpg?v=2" alt="Poster for the monthly Neurodiversity support group with Mel Sims at Lymington Community Centre. Details are below." width="1200" height="1697" loading="lazy"></a>
      <figcaption class="stack-sm"><p class="eyebrow">Monthly · Community Centre, Lymington</p><h2>Neurodivergent Community Group</h2>
        <p><strong>Next one:</strong> Tuesday 26 January 2027, 6.30pm to 8pm</p>
        <p><strong>Where:</strong> McLellan, Lymington Community Centre, New Street, SO41 9BQ</p>
        <p><strong>Cost:</strong> £5 on the day, including refreshments. All proceeds go to the Community Centre.</p>
        <p><strong>No booking required.</strong> It doesn't matter if you can't stay for the whole session.</p></figcaption>
    </figure>
    <figure class="poster">
      <a href="images/poster-different-minds.jpg?v=2" aria-label="Open the Different Minds art group poster full size"><img src="images/poster-different-minds.jpg?v=2" alt="Poster for Different Minds, a Neurodivergent art group with Mel Sims and Jane Corner at spudWORKS in Sway. Details are below." width="1200" height="1697" loading="lazy"></a>
      <figcaption class="stack-sm"><p class="eyebrow">Monthly · Sway, Spud Art</p><h2>Different Minds Art Group</h2>
        <p>A Neurodivergent relaxed space with no experience necessary.</p>
        <p><strong>When:</strong> one Monday a month, 6pm to 7.30pm</p>
        <p><strong>Where:</strong> spudWORKS, Station Road, Sway, SO41 6BA</p>
        <p><strong>Cost:</strong> £40 for 4 sessions</p>
        <p style="font-weight:700">{ext('https://www.spud.org.uk/different-minds', 'Art group page on the spud website →')}</p></figcaption>
    </figure>
  </div>
</section>

<section class="section section--white">
  <div class="wrap split">
    <div class="side stack-sm"><h2>From the groups</h2>{RATING}</div>
    <div class="main">{review_cards(GOOGLE_EVENTS, light=True).replace('class="quote quote--light"', 'class="quote quote--light" style="background:var(--sage)"')}</div>
  </div>
</section>''')

# ---------------- Pricing ----------------
page('pricing.html', 'ADHD &amp; Autism Coaching Prices — Mel Sims',
     'ADHD, Autism and AuDHD Coaching in blocks of 6 sessions: £570 daytime 75 min, £870 daytime 120 min, £870 evening 75 min. Free 20-minute discovery call.',
     f'''<section class="page-hero">
  <div class="wrap centered stack">
    <h1>Simple, upfront pricing</h1>
    <p class="lead">Want to live a more authentic life and feel more in control of your feelings? Coaching comes as a block of 6 sessions — enough time to make real change. Everyone starts with a free 20-minute call.</p>
  </div>
</section>

<section class="section">
  <div class="wrap grid3" style="align-items:stretch">
    <div class="card card--line">
      <h2 style="font-size:24px">Daytime · 75 min</h2>
      <p class="price"><strong>£570</strong><span class="muted">for 6 sessions</span></p>
      <p class="muted">£95 a session</p>
      <ul class="ticks"><li>6 × 75-minute sessions</li><li>In person in Lymington or by video</li><li>A good place to start</li></ul>
      <a class="btn btn--outline" href="contact.html" style="margin-top:auto">Book a FREE Discovery Call</a>
    </div>
    <div class="card card--feature">
      <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between"><h2 style="font-size:24px">Daytime · 120 min</h2><span class="tag">Longer Sessions</span></div>
      <p class="price"><strong>£870</strong><span class="muted">for 6 sessions</span></p>
      <p class="muted">£145 a session</p>
      <ul class="ticks"><li>6 × 2-hour sessions</li><li>In person or by video</li></ul>
      <a class="btn btn--coral" href="contact.html" style="margin-top:auto">Book a FREE Discovery Call</a>
    </div>
    <div class="card card--line">
      <h2 style="font-size:24px">Evening · 75 min</h2>
      <p class="price"><strong>£870</strong><span class="muted">for 6 sessions</span></p>
      <p class="muted">£145 a session</p>
      <ul class="ticks"><li>6 × 75-minute sessions after 5pm</li><li>Only 2 evenings a week</li><li>Waiting list — ask about availability</li></ul>
      <a class="btn btn--outline" href="contact.html" style="margin-top:auto">Join the waiting list</a>
    </div>
  </div>
</section>

<section class="section section--white">
  <div class="wrap split">
    <div class="side card card--lilac">
      <img src="images/access-to-work.jpeg" alt="Access to Work — making work possible" width="150" height="150" loading="lazy" style="width:150px;height:150px;border-radius:18px">
      <p class="eyebrow">Funded Coaching</p>
      <h2 style="font-size:30px">Access to Work</h2>
      <p>Awarded Workplace Strategy funding? I'm a supplier.</p>
      <p style="font-size:24px;line-height:1.3;font-weight:700">I will beat any quote you show me.</p>
      <p class="muted" style="font-size:16px">For like-for-like Coaching, with a written quote.</p>
      <p style="font-weight:700"><a href="workplace.html">About workplace Coaching →</a></p>
    </div>
    <div class="main stack">
      <h2 style="font-size:36px">Good to know</h2>
      <div class="faq stack-sm"><h3 style="font-size:19px">How do I pay?</h3><p class="muted">All 6 sessions are paid for in advance. They don't need to be used on consecutive weeks.</p></div>
      <div class="faq stack-sm"><h3 style="font-size:19px">In person or video?</h3><p class="muted">Both are available. When you get in touch, let me know which you'd prefer and whether daytime or evening suits you. Prices for 75-minute daytime and evening sessions differ.</p></div>
      <div class="faq stack-sm"><h3 style="font-size:19px">Couples, schools or companies?</h3><p class="muted"><a href="contact.html">Get in touch</a> with an overview and I'll put together a quote.</p></div>
    </div>
  </div>
</section>''')

# ---------------- Contact ----------------
page('contact.html', 'ADHD &amp; Autism Coach in Lymington, New Forest, near Dorset — Contact Mel Sims',
     'Book a free 20-minute call with Mel Sims, ADHD and Autism Coach in Lymington, New Forest, Hampshire. In person, easy to reach from Dorset, Christchurch, Bournemouth, New Milton, Brockenhurst, Beaulieu, Hythe, Totton and Southampton, or online.',
     f'''<section class="page-hero">
  <div class="wrap" style="align-items:flex-start">
    <div class="text stack" style="flex:1 1 400px">
      <img class="contact-img" src="images/dolls-together.jpg" alt="Eleven colourful hand-painted nesting dolls on a wooden table, each one different" width="1200" height="1000">
      <h1>I would love to hear from you</h1>
      <p class="lead">Fill in the form or <a href="mailto:{EMAIL}">email me</a> to book your free 20-minute discovery call. The form takes about a minute, and only your name and email are needed.</p>
      <div class="card card--sage">
        <h2 style="font-size:20px">What happens next</h2>
        <ol style="margin:0;padding-left:22px"><li>I'll reply by email to arrange a time.</li><li>We chat for 20 minutes.</li><li>You decide — no pressure at all.</li></ol>
      </div>
    </div>

    <form class="form" id="contact-form" style="flex:1 1 520px" action="https://api.web3forms.com/submit" method="POST" data-email="{EMAIL}">
      <input type="hidden" name="access_key" value="{FORM_ID}">
      <input type="hidden" name="subject" value="New discovery call request from the website">
      <input type="checkbox" name="botcheck" tabindex="-1" aria-hidden="true" style="display:none">
      <div class="row">
        <label class="field">Your name<input type="text" name="name" autocomplete="name" required></label>
        <label class="field">Your email<input type="email" name="email" autocomplete="email" required></label>
      </div>
      <fieldset>
        <legend>What would you like help with? <span style="font-weight:400;color:var(--muted)">(tick any)</span></legend>
        <div class="check-chips">
          <label><input type="checkbox" name="help" value="ADHD / Autism / AuDHD">ADHD / Autism / AuDHD</label>
          <label><input type="checkbox" name="help" value="Access to Work">Access to Work</label>
          <label><input type="checkbox" name="help" value="Couples">Couples</label>
          <label><input type="checkbox" name="help" value="My child">My child</label>
          <label><input type="checkbox" name="help" value="Parenting">Parenting</label>
        </div>
      </fieldset>
      <fieldset>
        <legend>Session preferences <span style="font-weight:400;color:var(--muted)">(optional)</span></legend>
        <div class="check-chips">
          <label><input type="checkbox" name="prefer" value="In person">In person</label>
          <label><input type="checkbox" name="prefer" value="Video">Video</label>
          <label><input type="checkbox" name="prefer" value="Daytime">Daytime</label>
          <label><input type="checkbox" name="prefer" value="Evening">Evening</label>
        </div>
      </fieldset>
      <label class="field">Anything you'd like me to know? <span class="hint">Optional — a sentence is plenty.</span><textarea name="message" rows="4"></textarea></label>
      <button class="btn btn--dark" type="submit" style="align-self:flex-start">Request My FREE Call</button>
      <p class="form-note">If you get distracted, don't worry — what you've typed is saved on this device until you send it.</p>
      <p class="form-note" id="form-status" role="status"></p>
    </form>
    <div class="contact-more">
      <div class="contact-faqs">
      <details class="faq-d"><summary>What happens on the free call?</summary><p>We talk about what's going on for you and what you'd like to change. You don't need to prepare anything, have a diagnosis or know the right words. There's no hard sell, and it's fine to say “not right now”.</p></details>
      <details class="faq-d"><summary>I don't like phone calls. Is that OK?</summary><p>Completely. We'll arrange everything by email, and the call itself can be on video with your camera off if you prefer.</p></details>
      </div>
      <div class="contact-card">
        <img class="contact-banner" src="images/logo-mel-banner.webp" alt="Mel Sims ADHD &amp; Autism Coach, ICF Associate Certified Coach, Lymington, New Forest and online" width="1160" height="500" loading="lazy">
        <div class="stack-sm">
        <p><strong>Email:</strong> <a class="mail-link" href="mailto:{EMAIL}">{MAIL_ICON}{EMAIL}</a></p>
        <p><strong>Where:</strong> Lymington, on the outskirts of the New Forest, Hampshire, near Dorset · video UK &amp; worldwide. <a href="#getting-here">Getting here</a></p>
        <p><strong>Find me:</strong> {ext(INSTAGRAM, 'Instagram')} · {ext(FACEBOOK, 'Facebook')} · {ext(LINKEDIN, 'LinkedIn')} · {ext(YOUTUBE, 'YouTube')} · {ext(TIKTOK, 'TikTok')}</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--white" id="getting-here">
  <div class="wrap stack" style="gap:32px">
    <div class="stack-sm">
      <h2>In-person ADHD and Autism Coaching in Lymington, New Forest</h2>
      <p class="lead">I'm based in Lymington, on the outskirts of the New Forest in Hampshire, close to the Dorset border. You can drive, come by train or meet me on video.</p>
    </div>
    <div class="travel">
      <figure class="travel-fig"><svg class="travel-map" viewBox="82 40 640 620" role="img" aria-labelledby="map-title map-desc"><title id="map-title">Drive times to Mel in Lymington</title><desc id="map-desc">Approximate drive times: Brockenhurst 10 minutes, Beaulieu 15, New Milton 15, Christchurch 25, Hythe 25, Totton 30, Bournemouth 35 and Southampton 35. The railway links Southampton, Totton, New Milton, Christchurch and Bournemouth through Brockenhurst to Lymington Town.</desc><circle cx="404" cy="352" r="290" fill="#F5F7F4" stroke="#0F1A3D" stroke-opacity=".28" stroke-width="2" stroke-dasharray="3 7"/><circle cx="404" cy="352" r="218" fill="#EAF1EC" stroke="#0F1A3D" stroke-opacity=".28" stroke-width="2" stroke-dasharray="3 7"/><circle cx="404" cy="352" r="145" fill="#DCE8E1" stroke="#0F1A3D" stroke-opacity=".28" stroke-width="2" stroke-dasharray="3 7"/><circle cx="404" cy="352" r="72" fill="#C9DBD0" stroke="#0F1A3D" stroke-opacity=".28" stroke-width="2" stroke-dasharray="3 7"/><text x="507" y="461" class="m-ring">20 min</text><text x="558" y="512" class="m-ring">30 min</text><text x="609" y="563" class="m-ring">40 min</text><polyline points="523,128 451,140 376,285 295,359 225,378 154,393" class="m-rail"/><polyline points="376,285 404,352" class="m-rail"/><rect x="514" y="119" width="18" height="18" rx="4" fill="#fff" stroke="#0F1A3D" stroke-width="4"/><text x="523" y="82" text-anchor="middle" class="m-town">Southampton<tspan x="523" dy="24" class="m-min">35 min</tspan></text><rect x="367" y="276" width="18" height="18" rx="4" fill="#fff" stroke="#0F1A3D" stroke-width="4"/><text x="358" y="263" text-anchor="end" class="m-town">Brockenhurst<tspan x="358" dy="24" class="m-min">10 min</tspan></text><rect x="286" y="350" width="18" height="18" rx="4" fill="#fff" stroke="#0F1A3D" stroke-width="4"/><text x="300" y="397" text-anchor="middle" class="m-town">New Milton<tspan x="300" dy="24" class="m-min">15 min</tspan></text><rect x="216" y="369" width="18" height="18" rx="4" fill="#fff" stroke="#0F1A3D" stroke-width="4"/><text x="222" y="334" text-anchor="middle" class="m-town">Christchurch<tspan x="222" dy="24" class="m-min">25 min</tspan></text><rect x="145" y="384" width="18" height="18" rx="4" fill="#fff" stroke="#0F1A3D" stroke-width="4"/><text x="156" y="431" text-anchor="middle" class="m-town">Bournemouth<tspan x="156" dy="24" class="m-min">35 min</tspan></text><rect x="442" y="131" width="18" height="18" rx="4" fill="#fff" stroke="#0F1A3D" stroke-width="4"/><text x="433" y="134" text-anchor="end" class="m-town">Totton<tspan x="433" dy="24" class="m-min">30 min</tspan></text><circle cx="517" cy="211" r="9" fill="#0F1A3D" stroke="#fff" stroke-width="3"/><text x="535" y="209" class="m-town">Hythe<tspan x="535" dy="24" class="m-min">25 min</tspan></text><circle cx="479" cy="273" r="9" fill="#0F1A3D" stroke="#fff" stroke-width="3"/><text x="497" y="271" class="m-town">Beaulieu<tspan x="497" dy="24" class="m-min">15 min</tspan></text><circle cx="404" cy="352" r="15" fill="#F08A5D" stroke="#0F1A3D" stroke-width="4"/><text x="428" y="356" class="m-home">Lymington</text><text x="250" y="205" text-anchor="middle" class="m-area">New Forest</text><text x="384" y="517" text-anchor="middle" class="m-area m-sea">The Solent</text></svg><figcaption class="muted">Each ring is about 10 minutes further by car. The dashed line is the railway, and the squares are places with a train station.</figcaption></figure>
      <div class="stack">
        <div class="card card--sage">
          <h3>By car</h3>
          <ul class="times"><li><span>Brockenhurst</span><strong>about 10 min</strong></li><li><span>Beaulieu</span><strong>about 15 min</strong></li><li><span>New Milton</span><strong>about 15 min</strong></li><li><span>Christchurch</span><strong>about 25 min</strong></li><li><span>Hythe</span><strong>about 25 min</strong></li><li><span>Totton</span><strong>about 30 min</strong></li><li><span>Bournemouth</span><strong>about 35 min</strong></li><li><span>Southampton</span><strong>about 35 min</strong></li></ul>
          <p class="muted">Allow longer in summer and at busy times.</p>
        </div>
        <div class="card card--lilac">
          <h3>By train</h3>
          <p>I'm a 10-minute walk from <strong>Lymington Town</strong> station.</p>
          <p>Change at <strong>Brockenhurst</strong>, where the train to Lymington takes about 8 minutes. You can reach Brockenhurst from Southampton Central, Totton, New Milton, Christchurch and Bournemouth.</p>
          <p style="font-weight:700">{ext('https://www.nationalrail.co.uk/', 'Check train times →')}</p>
        </div>
      </div>
    </div>
  </div>
</section>''')

# ---------------- Page not found (shown for mistyped or old addresses) ----------------
page('404.html', 'Page not found — Mel Sims ADHD &amp; Autism Coach',
     'This page has moved or the address has a typo. Find your way back to Mel Sims ADHD &amp; Autism Coach.',
     f'''<section class="section">
  <div class="wrap stack" style="gap:28px">
    <div class="stack-sm">
      <h1>Sorry, I can't find that page</h1>
      <p class="lead">It may have moved, or there may be a typo in the address. You haven't done anything wrong.</p>
    </div>
    <div class="btn-row"><a class="btn btn--dark" href="index.html">Go to the Home page</a><a class="btn btn--outline" href="contact.html">Contact me</a></div>
    <div class="stack-sm">
      <h2>You might be looking for</h2>
      <ul class="ticks">{''.join(f'<li><a href="{f}">{t}</a></li>' for f, t in SERVICES + [('events.html', 'Events and talks'), ('pricing.html', 'Pricing'), ('about.html', 'About Mel')])}</ul>
    </div>
  </div>
</section>''')
# This page can appear at any address, so its links must start from the top of the site. Google is asked not to list it.
import re
with open(os.path.join(OUT, '404.html'), encoding='utf-8') as f:
    html404 = f.read()
html404 = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)', r'\1="/', html404).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
with open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8') as f:
    f.write(html404)

# ---------------- Old WordPress addresses -> new pages (read by Cloudflare Pages) ----------------
OLD_ADDRESSES = {
    'about': '/about', 'contact': '/contact', 'pricing': '/pricing', 'reviews': '/#reviews',
    'events26': '/events', 'events2025': '/events', 'couplescoaching': '/couples', 'corporate': '/workplace', 'children': '/kids',
    'adhd-coach-autism-audhd': '/adhd-autism-audhd', 'adhd-coaching': '/adhd-autism-audhd',
}
with open(os.path.join(OUT, '_redirects'), 'w', encoding='utf-8') as f:
    f.write('# Made by build/build.py: sends old website addresses to the right new page\n')
    for old, new in OLD_ADDRESSES.items():
        if '/' + old != new:
            f.write(f'/{old} {new} 301\n')
        f.write(f'/{old}/ {new} 301\n')

print('built', sorted(f for f in os.listdir(OUT) if f.endswith('.html')))
