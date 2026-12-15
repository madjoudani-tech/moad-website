#!/usr/bin/env python3
"""Builds the static MOAD Agency pages into the repository root. Run from anywhere: python3 tools/build.py
Edit copy here, run it, check the pages, then commit. Assets (CSS, JS, fonts, images) live in /assets and are edited directly."""
import os, html
from urllib.parse import quote

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://themoadagency.com/"

NAV = [("styling.html", "Personal Styling"), ("brands.html", "Brands"), ("about.html", "About"), ("contact.html", "Contact")]
ARROW = '<span class="arr" aria-hidden="true">&rarr;</span>'
CHEVRON = '<svg aria-hidden="true" width="12" height="8" viewBox="0 0 12 8"><path d="M1 1l5 5 5-5" fill="none" stroke="#141414" stroke-width="1.2"/></svg>'

BRAND_SERVICES = [
    ("The Brand Review", "We review your brand as it is today and give you a written plan with clear priorities."),
    ("The Brand Identity", "For new brands, rebrands, or brands that need to look consistent. Positioning, voice, logo, colours, type and guidelines."),
    ("Creative Direction", "Ongoing monthly direction for your content, campaigns and social media."),
    ("Campaign Direction", "Concept, styling and direction on set for campaigns, editorials, lookbooks and ecommerce."),
]
PRIVATE_SERVICES = [
    ("The Consultation", "A 30 minute call to understand what you need, and which service fits.", "book"),
    ("The Style Guide", "Remote. The colours, shapes and pieces that suit you, set out in a guide you keep.", "enquire"),
    ("The Wardrobe Edit", "What to keep, what to let go, and what is missing.", "enquire"),
    ("Private Shopping", "In store with you, or sourced in advance.", "enquire"),
    ("The Find", "One specific piece, or one that is hard to find.", "enquire"),
    ("The Private Client", "Ongoing styling, by application. A small number of clients at a time.", "apply"),
]


def enquire_href(service):
    return "contact.html?service=" + quote(service) + "#enquire"


def head(title, desc, path, noindex=False):
    canon = BASE + ("" if path == "index.html" else path)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MOAD Agency">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/newsreader-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/hanken-grotesk-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
</head>
"""


def header(current):
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{h}"{cur if h == current else ""}>{t}</a>' for h, t in NAV)
    mlinks = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap">
<a class="brand" href="./" aria-label="MOAD Agency, home"><img src="assets/img/moad-logo-horizontal-black.png" alt="MOAD agency" width="125" height="26"></a>
<nav class="nav" aria-label="Main">{links}</nav>
<button class="menu-toggle" type="button" aria-controls="menu" aria-expanded="false">MENU</button>
</div>
</header>
<div class="menu on-dark" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
<div class="menu-top">
<a href="./" aria-label="MOAD Agency, home"><img src="assets/img/moad-logo-horizontal-pearl.png" alt="MOAD agency" width="96" height="20"></a>
<button class="menu-close" type="button">CLOSE</button>
</div>
<nav aria-label="Main">{mlinks}</nav>
<div class="menu-foot">
<a class="btn btn-secondary js-book" href="https://calendly.com/madjoudani/30min">Book a consultation</a>
<div class="row"><a href="mailto:info@themoadagency.com">info@themoadagency.com</a><a href="https://www.instagram.com/moadagency/" target="_blank" rel="noopener">Instagram</a></div>
</div>
</div>
<main id="main">
"""


def band(title, text, primary, secondary=None):
    p_label, p_href, p_cls = primary
    sec = ""
    if secondary:
        s_label, s_href, s_cls = secondary
        sec = f'<a class="btn btn-secondary{s_cls}" href="{s_href}">{s_label}</a>'
    return f"""<section class="band on-dark" aria-label="Enquire">
<div class="wrap">
<h2>{title}</h2>
<div class="side">
<p>{text}</p>
<div class="btn-row"><a class="btn btn-primary{p_cls}" href="{p_href}">{p_label}</a>{sec}</div>
</div>
</div>
</section>
"""


def footer():
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""</main>
<footer class="site-footer on-dark">
<div class="wrap">
<div class="foot-main">
<div class="foot-logo"><img src="assets/img/moad-logo-stacked-pearl.png" alt="MOAD agency" width="150" height="70"></div>
<div class="foot-col"><p class="label">Pages</p>{nav}</div>
<div class="foot-col"><p class="label">Contact</p><a href="mailto:info@themoadagency.com">info@themoadagency.com</a><a href="https://www.instagram.com/moadagency/" target="_blank" rel="noopener">Instagram</a><a class="js-book" href="https://calendly.com/madjoudani/30min">Book a consultation</a></div>
</div>
<div class="foot-legal">
<p>&copy; 2026 MOAD Agency AB &middot; Org. nr. 559379-4018 &middot; Registered office: Grev Magnigatan 10, 114 55 Stockholm, Sweden</p>
<nav aria-label="Legal"><a href="privacy.html">Privacy policy</a><a href="cookies.html">Cookie policy</a></nav>
</div>
</div>
</footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


STEPS = """<ol class="steps">
<li><span class="num">01</span><h3 class="h3">Conversation</h3><p>We understand the brand, or the wardrobe, and what it needs.</p></li>
<li><span class="num">02</span><h3 class="h3">Proposal</h3><p>Scope, timeline and a fixed fee, in writing.</p></li>
<li><span class="num">03</span><h3 class="h3">Start</h3><p>We confirm the plan and begin.</p></li>
<li><span class="num">04</span><h3 class="h3">The work</h3><p>Two rounds of feedback at set points.</p></li>
<li><span class="num">05</span><h3 class="h3">Delivery</h3><p>Final files, guidelines and a handover call.</p></li>
</ol>"""

PORTRAIT = ('<img class="portrait{extra}" src="assets/img/founder-portrait.jpg" '
            'srcset="assets/img/founder-portrait-700.jpg 700w, assets/img/founder-portrait.jpg 1000w" '
            'sizes="(max-width:760px) 100vw, 42vw" width="1000" height="1250" loading="lazy" '
            'alt="The founder of MOAD Agency, in a sheer white shirt and light jeans, seated on a grey sofa. Black and white portrait.">')


def home():
    h = head("MOAD Agency · We dress people and direct brands",
             "A boutique creative agency for personal styling and brand direction. Based in Europe, working worldwide.",
             "index.html")
    body = header("index.html") + f"""<section class="hero">
<div class="hero-text">
<div class="top">
<p class="label">Image. Identity. Direction.</p>
<h1 class="display">We dress people and <em>direct</em> brands.</h1>
</div>
<div class="bottom">
<p class="lead">A boutique creative agency for personal styling and brand direction. Based in Europe, working worldwide.</p>
<a class="btn btn-primary btn-full-mobile" href="contact.html#enquire">Enquire</a>
</div>
</div>
<div class="hero-media">
<img src="assets/img/private-shopping-rail.jpg" srcset="assets/img/private-shopping-rail-800.jpg 800w, assets/img/private-shopping-rail.jpg 1122w" sizes="(max-width:760px) 100vw, 50vw" width="1122" height="1402" fetchpriority="high" alt="A woman in a denim jacket and jeans choosing coats from a rolling clothing rail, outside a stone building in daylight.">
</div>
</section>

<section class="section"><div class="wrap">
<div class="trio">
<div><h2>Image</h2><p class="soft">How a brand looks. Campaigns, styling, visual storytelling and photography.</p></div>
<div><h2>Identity</h2><p class="soft">What makes a brand recognisable. Positioning, personality and visual identity.</p></div>
<div><h2>Direction</h2><p class="soft">Where the brand is going. Creative vision, strategy and communication.</p></div>
</div>
</div></section>

<section aria-label="Services"><div class="wrap">
<div class="doors">
<div class="door door-dark on-dark">
<p class="label">Personal Styling</p>
<h2>Personal styling, wardrobe and private shopping.</h2>
<p class="accent">With an honest eye for what belongs, and what does not.</p>
<a class="link" href="styling.html">Personal styling services {ARROW}</a>
</div>
<div class="door door-light">
<p class="label">Brands</p>
<h2>Strategy, positioning, campaigns and styling on set.</h2>
<p>For founders and independent brands.</p>
<a class="link" href="brands.html">Brand services {ARROW}</a>
</div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="statement">
<p class="label">The core idea</p>
<p class="serif">The <em>detailed eye</em>. It is what makes a good stylist and a good brand director, and it is why both sides of MOAD sit under one name.</p>
</div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="steps-head"><h2 class="h2">How we work</h2><p class="small soft">For brands and private clients alike.</p></div>
{STEPS}
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="split">
{PORTRAIT.format(extra=" portrait-full")}
<div class="copy">
<p class="label">About MOAD</p>
<h2 class="h2">A stylist's eye, and the commercial understanding of someone who has worked inside fashion brands.</h2>
<p class="soft">Nearly two decades in fashion and brand, across wholesale, customer experience and brand marketing. We know how fashion brands sell. We work with a small number of clients at a time.</p>
<a class="link" href="about.html">About MOAD {ARROW}</a>
</div>
</div>
</div></section>
""" + band("Tell us about your brand, or your wardrobe.", "We reply by email within one working day.",
           ("Enquire", "contact.html#enquire", ""), ("Book a consultation", "https://calendly.com/madjoudani/30min", " js-book")) + footer()
    return h + body


def brands():
    h = head("Brands · MOAD Agency",
             "Brand identity, image and direction for founders and independent brands. Bespoke projects, by proposal. Based in Europe, working worldwide.",
             "brands.html")
    rows = "".join(
        f'<li class="svc"><h3 class="h3">{n}</h3><p>{d}</p><a class="link" href="{enquire_href(n)}" aria-label="Enquire about {n}">Enquire {ARROW}</a></li>'
        for n, d in BRAND_SERVICES)
    body = header("brands.html") + f"""<section class="page-hero"><div class="wrap">
<div class="top">
<p class="label">Brands</p>
<h1 class="h1">Brand identity, image and direction.</h1>
</div>
<p class="lead">For founders and independent brands. Based in Europe, working worldwide.</p>
</div></section>

<section class="section"><div class="wrap">
<div class="svc-group">
<div class="intro"><p class="label">Services</p><h2>Four ways to work with us.</h2></div>
<ul class="svc-list">{rows}</ul>
</div>
</div></section>
""" + band("Bespoke projects. Enquire for a proposal.",
                   "Tell us where the brand is today and where it needs to go. We reply within one working day.",
                   ("Enquire", "contact.html?service=" + quote("Not sure yet") + "#enquire", "")) + footer()
    return h + body


def styling():
    h = head("Personal Styling · MOAD Agency",
             "Personal styling, wardrobe and private shopping, with an honest eye for what belongs. Every service is tailored. Working worldwide.",
             "styling.html")
    rows = ""
    for n, d, kind in PRIVATE_SERVICES:
        if kind == "book":
            act = f'<a class="link js-book" href="https://calendly.com/madjoudani/30min" aria-label="Book The Consultation">Book {ARROW}</a>'
        elif kind == "apply":
            act = f'<a class="link" href="{enquire_href(n)}" aria-label="Apply for The Private Client">Apply {ARROW}</a>'
        else:
            act = f'<a class="link" href="{enquire_href(n)}" aria-label="Enquire about {n}">Enquire {ARROW}</a>'
        rows += f'<li class="svc"><h3 class="h3">{n}</h3><p>{d}</p>{act}</li>'
    body = header("styling.html") + f"""<section class="page-hero"><div class="wrap">
<div class="top">
<p class="label">Personal Styling</p>
<h1 class="h1">Personal styling, wardrobe and private shopping.</h1>
<p class="accent">With an honest eye for what belongs, and what does not.</p>
</div>
<p class="lead">We start with what you already own. The aim is not to buy more. It is to understand what you need, and to own the right pieces.</p>
</div></section>

<section class="section"><div class="wrap">
<div class="svc-group">
<div class="intro"><p class="label">Services</p><h2>Six ways to work with us.</h2><p class="small soft" style="max-width:320px">Every service is tailored. Tell us what you need and we will send the details.</p></div>
<div>
<ul class="svc-list">{rows}</ul>
<p class="small soft" style="margin-top:28px">The cost of any clothing is separate and yours to keep.</p>
</div>
</div>
</div></section>
""" + band("Not sure where to start? Begin with The Consultation.", "A 30 minute call. We reply to every enquiry within one working day.",
           ("Book a consultation", "https://calendly.com/madjoudani/30min", " js-book"), ("Enquire", "contact.html?service=" + quote("Not sure yet") + "#enquire", "")) + footer()
    return h + body


def about():
    h = head("About · MOAD Agency",
             "MOAD is a boutique creative agency for personal styling and brand direction. Based in Europe, working worldwide.",
             "about.html")
    body = header("about.html") + f"""<section class="page-hero"><div class="wrap">
<div class="top">
<p class="label">About MOAD</p>
<h1 class="h1">We dress people and <em>direct</em> brands.</h1>
</div>
<p class="lead">MOAD is a boutique creative agency for personal styling and brand direction. We direct how brands look and how people dress. Based in Europe, working worldwide.</p>
</div></section>

<section class="section"><div class="wrap">
<div class="split even">
{PORTRAIT.format(extra=" portrait-full")}
<div class="copy">
<h2 class="h2">A stylist's eye, and the commercial understanding of someone who has worked inside fashion brands.</h2>
<p class="soft">MOAD was founded after nearly two decades in fashion and brand, across wholesale, customer experience and brand marketing. We know how fashion brands sell.</p>
<p class="soft">The same detailed eye that makes a good stylist makes a good brand director. That is why both sides of MOAD sit under one name.</p>
</div>
</div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="pair">
<div><p class="label">Styling clients</p><p class="serif">A small number of private clients who value discretion and want the work done for them. Worldwide.</p></div>
<div><p class="label">Brand clients</p><p class="serif">Founders and independent brands, across industries.</p></div>
</div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="steps-head"><h2 class="h2">How we work</h2></div>
{STEPS}
</div></section>
""" + band("Tell us about your brand, or your wardrobe.", "We reply by email within one working day.",
           ("Enquire", "contact.html#enquire", ""), ("Book a consultation", "https://calendly.com/madjoudani/30min", " js-book")) + footer()
    return h + body


def contact():
    h = head("Contact · MOAD Agency",
             "Tell us about your brand, or your wardrobe. Email info@themoadagency.com or send an enquiry. We reply within one working day.",
             "contact.html")
    opts_b = "".join(f"<option>{n}</option>" for n, _ in BRAND_SERVICES)
    opts_p = "".join(f"<option>{n}</option>" for n, _, _ in PRIVATE_SERVICES)
    body = header("contact.html") + f"""<section class="section"><div class="wrap">
<div class="contact">
<div class="info">
<div style="display:flex;flex-direction:column;gap:28px">
<p class="label">Contact</p>
<h1 class="h1" style="font-size:clamp(42px,5vw,64px)">Tell us about your brand, or your wardrobe.</h1>
</div>
<div class="block rule-top">
<p class="label">Email</p>
<a class="email" href="mailto:info@themoadagency.com?subject=Enquiry%20from%20the%20MOAD%20website">info@themoadagency.com</a>
<p class="small soft">We reply within one working day.</p>
</div>
<div class="block" style="border-top:1px solid var(--pearl)">
<p class="label">Prefer to talk</p>
<p class="small soft">Book The Consultation, a 30 minute call. You see live availability and choose a time.</p>
<div><a class="btn btn-secondary js-book" href="https://calendly.com/madjoudani/30min">Book a consultation</a></div>
</div>
</div>

<form class="form" id="enquiry-form" action="https://api.web3forms.com/submit" method="POST" novalidate aria-labelledby="enquire">
<p class="label" id="enquire">Or send an enquiry</p>
<input type="hidden" name="access_key" value="039922f9-a94c-4ae1-a0da-48749efee97e">
<input type="hidden" name="subject" value="Website enquiry">
<input type="hidden" name="from_name" value="MOAD website">
<input type="hidden" name="redirect" value="https://themoadagency.com/thankyou.html">
<div class="hp" aria-hidden="true"><label for="f-honey">Leave this empty</label><input id="f-honey" type="text" name="website_url" tabindex="-1" autocomplete="off"></div>
<div class="field"><label for="f-name">Your name</label><input id="f-name" type="text" name="name" autocomplete="name" required><p class="err" id="e-name">Please add your name.</p></div>
<div class="field"><label for="f-email">Email address</label><input id="f-email" type="email" name="email" autocomplete="email" inputmode="email" required><p class="err" id="e-email">Please add a valid email address.</p></div>
<div class="field"><label for="f-interest">I am interested in</label>
<div class="select"><select id="f-interest" name="interest">
<option>Not sure yet</option>
<optgroup label="Personal Styling">{opts_p}</optgroup>
<optgroup label="Brands">{opts_b}</optgroup>
</select>{CHEVRON}</div></div>
<div class="field"><label for="f-message">Tell us what you are looking for</label><textarea id="f-message" name="message" rows="4" required></textarea><p class="err" id="e-message">Please tell us a little about what you need.</p></div>
<div class="form-actions">
<button class="btn btn-primary" type="submit">Send enquiry</button>
<p class="small soft">We use your details only to reply to your enquiry.</p>
<a class="link" href="privacy.html" style="padding:0">Privacy policy {ARROW}</a>
</div>
<div class="form-ok" id="form-ok" tabindex="-1" role="status">
<p class="label">Thank you</p>
<p class="h3">Your message has arrived.</p>
<p class="soft">We will reply by email within one working day. If you do not see it, please check your junk or promotions folder.</p>
</div>
</form>
</div>
</div></section>
""" + footer()
    return h + body


def legal_page(path, title, desc, label, h1, sections):
    h = head(title, desc, path)
    content = "".join(f"<h2>{t}</h2>{b}" for t, b in sections)
    body = header(path) + f"""<section class="page-hero"><div class="wrap">
<div class="top"><p class="label">{label}</p><h1 class="h1">{h1}</h1></div>
<p class="lead">Last updated 14 December 2026.</p>
</div></section>
<section class="section legal-section"><div class="wrap"><div class="legal">{content}</div></div></section>
""" + footer()
    return h + body


CONTROLLER = "<p>MOAD Agency AB, Org. nr. 559379-4018, Grev Magnigatan 10, 114 55 Stockholm, Sweden. Email: <a href=\"mailto:info@themoadagency.com\">info@themoadagency.com</a>.</p>"

PRIVACY = [
    ("Who we are", "<p>This policy explains how MOAD Agency AB handles personal data when you visit themoadagency.com, contact us or work with us. MOAD Agency AB is the controller of that data.</p>" + CONTROLLER),
    ("What we collect", """<ul>
<li><strong>Enquiries.</strong> When you use our enquiry form or email us: your name, email address, the service you are interested in and your message.</li>
<li><strong>Bookings.</strong> When you book The Consultation through Calendly: your name, email address, the time you choose and any answers you give in the booking form.</li>
<li><strong>Clients.</strong> When you work with us: the contact, project and billing details needed to deliver the service and invoice it. For styling clients this can include sizes, preferences and photographs you choose to share.</li>
<li><strong>Visits.</strong> Our hosting provider records technical data such as your IP address and browser type in server logs, to keep the site secure and working. We do not use analytics or advertising trackers.</li>
</ul>"""),
    ("Why we use it, and on what basis", """<ul>
<li>To reply to your enquiry and arrange a consultation: our legitimate interest in answering you, or steps you ask us to take before an agreement.</li>
<li>To deliver the services you book: performance of our agreement with you.</li>
<li>To keep accounting records: our legal obligation under Swedish bookkeeping law.</li>
<li>To keep the website secure: our legitimate interest in a safe, working site.</li>
</ul><p>We do not sell your data and we do not send marketing emails without your consent.</p>"""),
    ("Who we share it with", """<p>We use a small number of service providers who process data on our behalf:</p>
<ul>
<li>Web3Forms (web3forms.com), which delivers the enquiry form to our inbox.</li>
<li>Calendly, which runs our booking calendar.</li>
<li>GitHub Pages, which hosts this website.</li>
<li>Our email provider, which stores our correspondence.</li>
</ul>
<p>Some of these providers are based in, or may process data in, the United States. Where data leaves the EU and EEA, the transfer relies on safeguards such as the EU Standard Contractual Clauses or the EU and US Data Privacy Framework, as set out in each provider's terms.</p>"""),
    ("How long we keep it", "<p>Enquiries that do not lead to working together are deleted within 12 months. Client records are kept for as long as we work together, and accounting records for seven years, as Swedish law requires.</p>"),
    ("Your rights", """<p>You can ask us to access, correct or delete your data, to limit how we use it, to move it to another provider, or object to our use of it. Email <a href="mailto:info@themoadagency.com">info@themoadagency.com</a> and we will reply within one month.</p>
<p>You can also complain to the Swedish Authority for Privacy Protection (Integritetsskyddsmyndigheten, imy.se), or to the data protection authority where you live.</p>"""),
    ("Cookies", "<p>Our own website sets no cookies. See our <a href=\"cookies.html\">cookie policy</a> for the details, including what happens when you book through Calendly.</p>"),
    ("Changes", "<p>If we change this policy, we will update the date at the top of this page.</p>"),
]

COOKIES = [
    ("Our website", "<p>themoadagency.com sets no cookies of its own and uses no analytics or advertising trackers. Our fonts and images are served from our own website, not from third parties. Because nothing is stored on your device when you browse, we do not show a cookie banner.</p>"),
    ("Booking through Calendly", "<p>Calendly loads only when you choose to book a consultation. When it opens, Calendly may set cookies that it needs to run the booking calendar, and may ask for your consent to others. Those cookies are managed by Calendly under its own cookie policy at calendly.com.</p>"),
    ("The enquiry form", "<p>When you send an enquiry, your message is delivered to us through FormSubmit. This does not place cookies on your device.</p>"),
    ("Instagram", "<p>We link to our Instagram profile but do not embed it. Instagram only sets cookies if you follow the link and visit Instagram.</p>"),
    ("Questions", "<p>Email <a href=\"mailto:info@themoadagency.com\">info@themoadagency.com</a>. Our <a href=\"privacy.html\">privacy policy</a> explains how we handle personal data.</p>"),
]


def thankyou():
    h = head("Thank you · MOAD Agency", "Your payment has come through.", "thankyou.html", noindex=True)
    body = header("") + f"""<section class="section"><div class="wrap" style="max-width:860px">
<p class="label">Payment received</p>
<h1 class="h1" style="margin:24px 0 24px">Thank you.</h1>
<p class="lead">Your payment has come through and your place is confirmed. Here is what happens next.</p>
<ol class="steps" style="grid-template-columns:1fr;margin-top:48px;gap:0">
<li><span class="num">01</span><h3 class="h3">Check your inbox</h3><p>You will get a receipt straight away, and we will email you personally within one working day.</p></li>
<li><span class="num">02</span><h3 class="h3">Book your time</h3><p>Choose a time that suits you. If your service is remote, this is our starting call.</p></li>
<li><span class="num">03</span><h3 class="h3">We begin</h3><p>From there we take care of the rest and keep you updated.</p></li>
</ol>
<div class="btn-row" style="margin-top:48px"><a class="btn btn-primary js-book" href="https://calendly.com/madjoudani/30min">Book your time</a><a class="btn btn-secondary" href="./">Back to the website</a></div>
</div></section>
""" + footer()
    return h + body


def notfound():
    h = head("Page not found · MOAD Agency", "This page does not exist.", "404.html", noindex=True)
    body = header("") + """<section class="section"><div class="wrap" style="max-width:860px">
<p class="label">Page not found</p>
<h1 class="h1" style="margin:24px 0">This page does not exist.</h1>
<div class="btn-row"><a class="btn btn-primary" href="/">Go to the homepage</a><a class="btn btn-secondary" href="/contact.html">Contact us</a></div>
</div></section>
""" + footer()
    # 404 is served from any path, so its asset links must be absolute
    return (h + body).replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/') \
        .replace('href="favicon', 'href="/favicon').replace('href="apple-touch', 'href="/apple-touch') \
        .replace('href="./"', 'href="/"').replace('href="brands.html"', 'href="/brands.html"') \
        .replace('href="styling.html"', 'href="/styling.html"').replace('href="about.html"', 'href="/about.html"') \
        .replace('href="contact.html"', 'href="/contact.html"').replace('href="privacy.html"', 'href="/privacy.html"') \
        .replace('href="cookies.html"', 'href="/cookies.html"')


PAGES = {
    "index.html": home,
    "brands.html": brands,
    "styling.html": styling,
    "about.html": about,
    "contact.html": contact,
    "privacy.html": lambda: legal_page("privacy.html", "Privacy policy · MOAD Agency", "How MOAD Agency AB handles personal data.", "Privacy", "Privacy policy", PRIVACY),
    "cookies.html": lambda: legal_page("cookies.html", "Cookie policy · MOAD Agency", "How themoadagency.com uses cookies.", "Cookies", "Cookie policy", COOKIES),
    "thankyou.html": thankyou,
    "404.html": notfound,
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: https://themoadagency.com/sitemap.xml\n")
    urls = ["", "styling.html", "brands.html", "about.html", "contact.html", "privacy.html", "cookies.html"]
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in urls:
            f.write(f"  <url><loc>{BASE}{u}</loc></url>\n")
        f.write("</urlset>\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("built", len(PAGES), "pages")
