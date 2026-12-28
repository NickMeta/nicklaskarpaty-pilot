"""Undersidor som inte ligger i huvudmenyn.

Layout: text till vänster, bilder och filmer till höger (samma uppdelning som på startsidan).
Juridiksidan använder dramasidans layout: rubrik till vänster, brödtext till höger.
"""
import glob
import os
import re

import build as B
import stills as ST
import pages as P
from content import *  # noqa: F401,F403


def pic(stem, alt=""):
    """Lokal bild från media/wix/, i största sparade storlek. Visas obeskuren."""
    files = sorted(glob.glob(os.path.join(B.ROOT, "media", "wix", f"f828c5_{stem}*.jpg")), key=os.path.getsize)
    assert files, stem
    return img("media/wix/" + os.path.basename(files[-1]), alt)


def img(path, alt="", cls=""):
    return (path, alt)


def p(*texts):
    return "".join(f"<p>{t}</p>" for t in texts)


def quote(text, name="", role=""):
    cap = f"<figcaption><b>{B.e(name)}</b>{B.e(role)}</figcaption>" if name else ""
    return (f'<figure class="pullquote" style="margin:0"><div class="wrap">'
            f"<blockquote>{B.e(text)}</blockquote>{cap}</div></figure>")


def placeholder_quote(what):
    return ('<figure class="pullquote placeholder" style="margin:0"><div class="wrap">'
            f"<blockquote>Review quote to come: {B.e(what)}</blockquote>"
            "<figcaption><b>Placeholder</b>Name, title</figcaption></div></figure>")


def cta(heading, text="Tell me about the project and I'll tell you how I would approach it."):
    return f"""<section class="cta-band" aria-labelledby="cta-h"><div class="wrap">
    <h2 id="cta-h">{B.e(heading)}</h2><p>{B.e(text)}</p>
    <div class="row"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a></div>
  </div></section>"""


def split_page(path, h1, crumb, title, desc, intro, rows, after="", og=None, extra_schema=None, strict=False):
    """rows: lista med (rubrik-html, text-html, lista med bild-html)."""
    out = []
    for head, text, media in rows:
        items = [(B.asset(m[0]), B.e(m[1]), os.path.join(B.ROOT, m[0])) for m in media]
        out.append(f'<section class="srow"><div class="stext"><h2>{head}</h2>{text}</div>'
                   f'<div class="smedia">{ST.cells(items, strict)}</div></section>')
    schema = [B.person_schema(), B.org_schema(),
              {"@type": "WebPage", "@id": B.SITE + path, "url": B.SITE + path, "name": title, "description": desc, "inLanguage": "en"},
              B.crumbs_schema([("Home", "/"), (crumb, path)])] + (extra_schema or [])
    body = f"""{B.head(title, desc, path, og or B.abs_url('media/hero-poster.jpg'), schema)}
<body class="page">{B.header(path)}
<main id="main">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{B.url('/')}">Home</a><span>/</span>{B.e(crumb)}</nav>
    <header class="page-head"><h1>{B.e(h1)}</h1>{f'<p class="intro">{B.e(intro)}</p>' if intro else ''}</header>
  </div>
  <div class="split"><div class="wrap">{''.join(out)}</div></div>
  {after}
</main>
{B.footer()}"""
    B.write(path, body)


def vp(page):
    b = page["blocks"]
    x = lambda i: B.e(b[i]["x"], quote=False)

    def li(i):
        k, _, v = b[i]["x"].partition(":")
        return f"<li><strong>{B.e(k)}:</strong>{B.e(v)}</li>"
    alt = "Nicklas Karpaty, FSF testing an LED volume at Stockholm VP Studio"
    post = B.url("/post/" + VP_POST["slug"])
    rows = [
        ("Insights from Stockholm VP Studio", p(x(3), x(5), x(7)), [pic("7604f7", alt), img("media/img/vp-led-volume-hero.jpg", alt)]),
        ("What is Virtual Production?", p(x(9)), [img("media/img/vp-01.jpg", alt)]),
        ("The creative advantages", p(x(11)) + "<ul>" + li(12) + li(13) + li(14) + "</ul>", [img("media/img/vp-02.jpg", alt), img("media/img/vp-04.jpg", alt)]),
        ("The role of the DoP in ICVFX", p(x(16)), [pic("c8187b", alt)]),
        ("When it is the right choice", p(x(18), x(19), f'<a class="tlink" href="{post}">Read the full article</a>', x(25)), [img("media/img/vp-03.jpg", alt)]),
    ]
    path = page["path"]
    service = {"@type": "Service", "@id": B.SITE + path + "#service", "name": "Virtual production cinematography",
               "provider": {"@id": B.SITE + "/#person"}, "areaServed": ["Sweden", "Europe", "Worldwide"], "url": B.SITE + path}
    after = quote("A visionary creative partner with a rare gift for translating script subtext into compelling visual storytelling.",
                  "Patrik Dufwa", "Brand Producer") + cta("Planning a virtual production?")
    split_page(path, "Virtual Production & ICVFX: A Cinematographer's View", "Virtual Production", page["title"], page["desc"],
               "What an LED volume does for the image, the schedule and the budget, and when it is worth it.",
               rows, after, B.abs_url("media/img/vp-led-volume-hero.jpg"), [service])


def process(page):
    b = page["blocks"]
    x = lambda i: B.e(b[i]["x"], quote=False)
    a = "Cinematography by Nicklas Karpaty, FSF"
    rows = [
        ("1. Narrative drama: the visual subtext", p(x(5), x(6)), [pic("d39050", a)]),
        ("2. Commercial &amp; branding: aesthetic precision", p(x(8), x(9)), [pic("85b63d", a), pic("986482", a)]),
        ("3. Documentary: the art of observation", p(x(11), x(12)), [img("media/img/doc-04.jpg", a), img("media/img/doc-03.jpg", a)]),
        ("4. AI-driven previsualisation", p(x(14), x(23), f'<a class="tlink" href="{B.url("/content-ai")}">More about AI and previs</a>'), [pic("6e43e5", a), img("media/img/ai-previs-frontier-couple.jpg", "AI previs frame by Nicklas Karpaty: frontier couple in warm backlight"), img("media/img/ai-storyboard-notebook.jpg", "AI image by Nicklas Karpaty: notebook with storyboard frames")]),
    ]
    faq, sch = P.faq_html_and_schema()
    q = QUOTES[0]
    after = f'<div class="split faqwrap"><div class="wrap">{faq}</div></div>' + quote(*q) + cta("Planning a project?")
    split_page(page["path"], "Cinematography process", "Process", page["title"], page["desc"], b[3]["x"], rows, after,
               extra_schema=[sch], strict=True)


def ai(page):
    a = "AI previs frame by Nicklas Karpaty"
    rows = [
        ("AI previs",
         p("I build key frames for a film before we shoot it: light, lens, palette, weather and time of day. The director, the producer and the client can react to an image instead of a description.",
           "It is quick to try three versions of a scene in prep. It is expensive to discover on the shooting day that we had three different films in our heads."),
         [img("media/img/ai-previs-viking-longship.jpg", "AI previs frame by Nicklas Karpaty: Viking at the stern of a longship in cold fjord light"),
          img("media/img/ai-previs-control-room.jpg", "AI previs frame by Nicklas Karpaty: woman lit by monitors in a control room"),
          img("media/img/ai-previs-surveillance-wall.jpg", "AI previs frame by Nicklas Karpaty: woman seen from behind in front of a wall of screens"),
          img("media/img/ai-previs-washroom-mirror.jpg", "AI previs frame by Nicklas Karpaty: man at a washroom mirror under fluorescent light")]),
        ("Storyboarding &amp; visual development",
         p("From script or treatment I develop storyboards, mood frames and pitch material: how a sequence cuts together, what the world looks like and how the light changes through the story.",
           "Useful for financing and pitching, and then again as a shared reference for the whole crew."),
         [img("media/img/ai-moodboard-black-site.jpg", "Cinematography moodboard by Nicklas Karpaty for the thriller Black Site: cell, surveillance, corridors and exteriors, with notes on top light, haze and eyelight"),
          img("media/img/ai-moodboard-brotherhood.jpg", "Cinematography moodboard by Nicklas Karpaty for the western Brotherhood: dawn, day, last light, fire and lamp, with colour palettes"),
          img("media/img/ai-storyboard-sheet-brotherhood.jpg", "Storyboard sheet for Brotherhood: six black and white pencil frames with shot notes"),
          img("media/img/ai-character-sheet-frontiersman.jpg", "AI character sheet by Nicklas Karpaty: costume and details from several angles"),
          img("media/img/ai-previs-frontier-couple.jpg", "AI previs frame by Nicklas Karpaty: frontier couple in warm backlight")]),
        ("ShotWizard",
         p("I am developing ShotWizard, an app for planning and previsualising a shoot. It breaks a script down into camera setups, helps solve the scene with set and blocking, and draws the lighting plan for the gaffer and the crew.",
           "It comes out of the questions I answer in prep on every job: where is the camera, where are the actors, where is the light, and how many setups is this day really?"),
         [img("media/img/shotwizard-lighting.png", "ShotWizard app: lighting plan with fixtures, beams, shot list and colour temperature")]),
        ("Virtual production",
         p("When a script calls for an LED volume, previs and production start to merge. I help evaluate whether VP is the right call, and plan the light so that foreground and wall read as one image.",
           f'<a class="tlink" href="{B.url("/virtualproduction-cinematography")}">More about virtual production</a>'),
         [img("media/img/vp-led-volume-hero.jpg", "Nicklas Karpaty, FSF in an LED volume")]),
    ]
    path = page["path"]
    title = "AI Previs, Storyboarding & Virtual Production | Nicklas Karpaty, FSF"
    desc = "Cinematographer Nicklas Karpaty, FSF works with AI previs, storyboarding and virtual production, and is developing ShotWizard, an app for shot and lighting planning."
    service = {"@type": "Service", "@id": B.SITE + path + "#service", "name": "AI previsualisation and visual development",
               "provider": {"@id": B.SITE + "/#person"}, "areaServed": ["Sweden", "Europe", "Worldwide"], "url": B.SITE + path, "description": desc}
    after = quote("It's an immense relief to know I have Nicklas by my side. […] With Nicklas, however, there's rarely a need to fix things in post.",
                  "David Stavenow", "Film Director, Writer") + cta("Want to see your film before we shoot it?")
    split_page(path, "AI, VP & Visual Development", "AI & previs", title, desc,
               "Previs, storyboards and planning tools, so we can see the film together before we shoot it.",
               rows, after, B.abs_url("media/img/ai-previs-viking-longship.jpg"), [service])


def downloads(page):
    def pdf(label, path):
        return f'<a class="req" href="{B.url("/")}{path}">{label} <span aria-hidden="true">&rarr;</span></a>'

    def by_mail(subject):
        # Adressen syns i klartext: mejllänkar öppnar ingenting vettigt på datorer utan mejlprogram
        return f'<p>Request by email: <a class="mail" href="mailto:{EMAIL}?subject={subject}">{EMAIL}</a></p>'
    rows = [
        (pdf("Curriculum Vitae", "media/files/Nicklas-Karpaty-FSF-CV.pdf"), p("Selected credits in drama, documentary and branded film. January 2027, PDF, one page, 0.8 MB."),
         [img("media/portrait.jpg", "Nicklas Karpaty, FSF", "portrait-s")]),
        (pdf("The Cinematographer's Role", "media/cinematographers-role-nicklas-karpaty.pdf"),
         p("Free guide for directors and producers: what a cinematographer (DoP) does, from the first read of the script to the final grade. With eight questions to settle before day one. 2027 edition, PDF, 14 pages, 4.9 MB."),
         [img("media/img/cinematographers-role-guide.jpg", "Cover of the guide The Cinematographer's Role, 2027 edition, by Nicklas Karpaty, FSF")]),
        ("Press kit", p("Biography, portraits and stills, put together for your production, festival or publication.") + by_mail("Request%20press%20kit"), []),
        ("Selected work for your project", p("Tell me the genre and the brief, and I'll send the films that are most relevant to it.") + by_mail("Request%20selected%20work"), []),
    ]
    after = quote(*QUOTES[3])
    split_page(page["path"], "CV & Downloads", "CV & Downloads", "CV & Downloads | Nicklas Karpaty, FSF",
               "Download the CV of cinematographer Nicklas Karpaty, FSF and a free PDF guide to the cinematographer's role. Press kit and selected work on request.", "", rows, after)


def legal(page):
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    S = [
        ("privacy", "Who is responsible", p(f"This website is run by Nordic Light Cinematography AB (Nicklas Karpaty, FSF), Sweden, which is the controller of the personal data described here. Contact: {mail}, {PHONE}. Send me an email if you need the company registration number or postal address.")),
        ("", "What I process, and why", p("<strong>When you contact me</strong> by email or phone I process your name, contact details and what you write or tell me, so that I can answer you, prepare a quote and carry out an assignment. The legal basis is my legitimate interest in answering enquiries, or performance of a contract once we work together (GDPR Article 6(1)(f) and 6(1)(b)).",
                "<strong>When we work together</strong> I also process invoicing details. Accounting records are kept because the law requires it (Article 6(1)(c)).",
                "<strong>When you visit the site</strong> the hosting provider processes technical data such as your IP address to deliver the pages and keep them secure (legitimate interest, Article 6(1)(f)).",
                "I do not use analytics, advertising trackers or profiling, and I do not sell personal data.")),
        ("", "Who receives data", p("Service providers that I need to run the site and the business: web hosting, email, accounting, and Bunny.net (BunnyWay d.o.o., Slovenia) for film thumbnails and video playback.",
                "Some films are hosted on YouTube (Google) or Vimeo. Their players load only when you press play, and they then process data under their own privacy policies.",
                "Some providers may process data outside the EU/EEA. That only takes place with a safeguard the GDPR allows, such as the EU-US Data Privacy Framework or the European Commission's standard contractual clauses.")),
        ("", "How long I keep it", p("Enquiries that do not lead to work: up to 24 months after our last contact. Assignment correspondence: as long as needed for the assignment and any claims relating to it. Accounting records: seven years after the end of the financial year, as the Swedish Bookkeeping Act requires.")),
        ("", "Your rights", p("You can ask for a copy of your data, have it corrected or erased, ask me to restrict its use, object to processing based on legitimate interest, and receive data you have given me in a portable format. Write to " + mail + " and I will answer within one month.",
                'If you think I handle your data incorrectly, you can complain to the Swedish Authority for Privacy Protection (IMY), <a href="https://www.imy.se" rel="noopener">imy.se</a>, or to the supervisory authority where you live.')),
        ("cookies", "Cookies", p("This website sets no cookies of its own and uses no analytics or marketing cookies, which is why there is no cookie banner.",
                "A video player from Bunny.net, YouTube or Vimeo opens only when you choose to play a film. The player may then store information in your browser that it needs for playback.")),
        ("terms", "Terms of use", p("All films, stills, texts and graphics on this site are protected by copyright and belong to Nordic Light Cinematography AB, Nicklas Karpaty or the respective production companies, clients and rights holders. Client names and logos belong to their owners.",
                "You are welcome to view and link to the site. Copying, publishing or otherwise reusing material requires written permission. The material may not be used to train AI models without written permission.")),
        ("", "Liability", p("I work to keep the information here correct, but it is provided as it is and may change. I am not responsible for the content of external sites that this site links to. Nothing in these terms limits rights you have under mandatory law.")),
        ("", "Law and changes", p("These terms are governed by Swedish law, and disputes are settled by Swedish courts unless mandatory law says otherwise. If this page changes, the new version is published here.",
                "Last updated: 23 December 2026.")),
    ]
    sections = "".join(f'<section><h2{f" id={chr(34)}{i}{chr(34)}" if i else ""}>{h}</h2><div class="body">{t}</div></section>' for i, h, t in S)
    path = "/privacypolicy"
    title = "Privacy, Cookies & Terms | Nicklas Karpaty, FSF"
    desc = "How Nordic Light Cinematography AB handles personal data on nicklaskarpaty.com, and the terms for using the site."
    schema = [B.person_schema(), B.org_schema(),
              {"@type": "WebPage", "@id": B.SITE + path, "url": B.SITE + path, "name": title, "description": desc, "inLanguage": "en"},
              B.crumbs_schema([("Home", "/"), ("Privacy & terms", path)])]
    body = f"""{B.head(title, desc, path, B.abs_url('media/hero-poster.jpg'), schema)}
<body class="page">{B.header(path)}
<main id="main">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{B.url('/')}">Home</a><span>/</span>Privacy &amp; terms</nav>
    <header class="page-head"><h1>Privacy &amp; terms</h1>
      <nav class="jump" aria-label="On this page"><a href="#privacy">Privacy</a><a href="#cookies">Cookies</a><a href="#terms">Terms of use</a></nav></header>
  </div>
  <div class="prose legal"><div class="wrap">{sections}</div></div>
</main>
{B.footer()}"""
    B.write(path, body)


def not_found():
    path = "/404-sida"
    split_page(path, "Page not found", "Not found", "Page not found | Nicklas Karpaty, FSF",
               "The page you are looking for has moved or no longer exists.",
               "The page has moved or no longer exists. These links will take you further.",
               [("Films", p(*[f'<a class="tlink" href="{B.url(u)}">{t}</a>' for t, u in [
                   ("Drama &amp; Fiction", "/drama-cinematography"), ("Documentary", "/documentary-cinematography"),
                   ("Branded &amp; Fashion", "/branded-cinematography"), ("Blog", "/blog")]]), [])])


BUILDERS = {
    "/virtualproduction-cinematography": vp,
    "/cinematography-process": process,
    "/content-ai": ai,
    "/downloads": downloads,
    "/privacypolicy": legal,
}
