"""Writes every page of the site. The words are in content.py. After an edit, run: python3 build.py"""
import hashlib, pathlib, re
from html import escape
from content import *
here = pathlib.Path(__file__).parent
# A new version number whenever a file changes, so browsers never mix new pages with old styles
def versioned(f): return f"{f}?v={hashlib.sha256((here / f).read_bytes()).hexdigest()[:8]}"
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath fill='%23c9ccc8' d='M0 0h16v32H0z'/%3E%3Cpath fill='%232138d6' d='M16 0h16v32H16z'/%3E%3C/svg%3E"
JOBS = [[re.sub(r"<[^>]+>", "", x) for x in re.findall(r"<li>(.*?)</li>", j)] for j in (here / "parts/jobs.html").read_text().split("<article>")[1:]]
MENU = [("projects", "Projects"), ("experience", "Experience"), ("skills", "Skills"), ("cv", "CV"), ("contact", "Contact")]
NAME = {p["id"]: p["name"] for p in P}


def go(*links):
    return '<div class="go">' + "".join(f'<a{" class=main" if i == 0 else ""} href="{u}">{t}</a>' for i, (t, u) in enumerate(links)) + "</div>"


def page(name, title, desc, body, section=None, theme="ink", footer=True):
    nav = "".join(f'<a href="{f}.html"' + (' aria-current="page"' if f == name else ' class="on"' if f == section else "") + f">{t}</a>" for f, t in MENU)
    old = '<script>const old=location.hash.slice(1);if(["projects","experience","skills","contact"].includes(old))location.replace(old+".html")</script>\n' if name == "index" else ""
    foot = f'''<footer><p>Have an AI that needs checking?</p><a class="mailto" href="mailto:{MAIL}">{MAIL}</a><div class="go"><button type="button" data-copy="{MAIL}">Copy email</button><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a><a href="cv.html">CV</a></div></footer>''' if footer else ""
    (here / f"{name}.html").write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">{'<base href="/">' if name == "404" else ""}
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width">
<link rel="icon" href="{ICON}">
<link rel="preload" href="archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{versioned("style.css")}">
<script>document.documentElement.classList.add("js")</script>
{old}</head>
<body class="p-{theme}">
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><nav aria-label="Main"><a class="name" href="index.html">Rushit Patel</a>{nav}</nav></header>
<main id="main">
{body}
</main>
{foot}
<script src="{versioned("play.js")}"></script>
</body></html>
''')


def pair(i, tag="p"):
    a, b = PAIR[i]
    return f'''<div class="half said"><small>The AI says</small><{tag} class="huge">{a}</{tag}></div><div class="half found p-{i}"><small>{NAME[i]} finds</small><{tag} class="huge">{b}</{tag}></div>'''


# ---------- home ----------
def wrong(area, said, now, kind, pid):
    extra = f'<a href="mailto:{MAIL}">Email me yourself</a>' if pid == "agentqa" else ""
    return f'''<div class="f f-{area} p-{pid}" data-wrong="{pid}"><button type="button"><span class="huge">{said}</span></button><div class="fix"><s>{said}</s><p class="huge">{now}</p><p class="by">{kind}. <a href="{pid}.html">{NAME[pid]} catches that</a>{extra}</p></div></div>'''


def right(area, said, url, label):
    return f'''<div class="f f-{area} true"><button type="button"><span class="huge">{said}</span></button><p class="by" hidden>This one is true. <a href="{url}">{label}</a></p></div>'''


fields = sorted([(w[0], wrong(*w)) for w in WRONG] + [(r[0], right(*r)) for r in RIGHT])
ledger = "".join(f'''<a class="led p-{p["id"]}" href="{p["id"]}.html"><span class="half said"><span class="mid">{MISTAKE[p["id"]]}</span></span><span class="half found"><span class="nm">{p["name"]}</span><span class="mid">{PROOF[p["id"]][0]}</span><span>{PROOF[p["id"]][1]}</span></span></a>''' for p in P)
page("index", "Rushit Patel, AI QA engineer", "Rushit Patel is an AI QA engineer. An AI wrote his profile and got five things wrong. Can you find them?",
     f'''<section class="poster"><div class="f f-me"><h1>Rushit Patel finds what AI gets wrong</h1><div class="task"><p class="ask">I'm an AI QA engineer. An AI wrote the rest of this page about me, and <b>five of its lines are wrong.</b> Pick the ones you don't believe.</p><p class="ask done" hidden><b>Five out of five.</b> You just did my job. Now see how I do it on real AI systems.</p><div class="score"><span class="pips" aria-hidden="true">{"<i></i>" * 5}</span><span id="score" role="status">0 of 5 found</span></div><div class="go"><button type="button" id="all" class="main">Show me all five</button><a class="main" id="see" href="projects.html" hidden>See my projects</a><a href="cv.html">CV</a><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a></div></div></div>{"".join(f for _, f in fields)}</section>
<p class="fine">I planted the five mistakes. The results below are real, and each case study links to its source where it's public.</p>
<section class="ledger"><h2 class="huge">AI fails in patterns. I build tools that catch them.</h2>{ledger}</section>''')

# ---------- projects, one at a time ----------
tabs = "".join(f'<a class="p-{p["id"]}" href="#{p["id"]}">{p["name"]}</a>' for p in P)
panels = "".join(f'''<section class="panel p-{p["id"]}" id="{p["id"]}" aria-label="{p["name"]}"><div class="duo">{pair(p["id"])}</div><div class="cap"><h2 class="huge">{p["name"]}</h2><p>{p["line"]}</p>{go(("Read the case study", p["id"] + ".html"), ("Try it", p["id"] + ".html#play"))}</div></section>''' for p in P)
page("projects", "Projects | Rushit Patel", "Five projects that catch what AI gets wrong, by Rushit Patel.",
     f'<h1 class="skip">Projects</h1><div class="picker"><nav class="tabs" aria-label="Choose a project">{tabs}</nav>{panels}<div class="arrows"><button type="button" data-step="-1">Previous</button><span id="count"></span><button type="button" data-step="1">Next</button></div></div>')

# ---------- case studies ----------
GAME = {
 "vericore": ("lie", "Now you be the judge", "A chatbot makes three claims. One isn't in the facts. Which?", ""),
 "agentqa": ("agent", "Now test the agent", "Choose a test, then compare what it says with what it did.", "Example chats, written for this page."),
 "caseforge": ("bug", "Now plant a bug", "Add a bug to this checkout. Do the tests notice?", "A small copy of the idea. These tests really run, in your browser."),
 "memorylab": ("memory", "Now change its memory", "Give it a new fact and decide what it keeps.", "A small copy of the idea, with made-up notes."),
 "ticket-triage": ("sort", "Now sort some tickets", "Five tickets, four teams. Where does each one go?", "Tickets written for this page."),
}
PLAY = {"vericore": "Play the film, 3 min 42 s", "caseforge": "Play the film, 4 min 40 s", "memorylab": "Play, 39 seconds"}
TRACKS = {"vericore": '<track kind="captions" srclang="en" label="English" src="vericore-film.vtt">',
          "caseforge": '<track kind="captions" srclang="en" label="English" src="caseforge-film.vtt">'}
MEDIA = {
 "vericore": ("video", "vericore-film.mp4", "vericore-film.jpg", 1920, 1080, "VeriCore film with sound, 3 minutes 42 seconds. Captions can be switched on", "A real test of a real chatbot, in under four minutes. Turn the sound on, or switch on captions"),
 "agentqa": ("img", "agentqa.jpg", None, 1600, 666, "AgentQA dashboard: the release is blocked until its evidence is checked again, with four recorded results that passed", "The code changed, so the release is blocked"),
 "caseforge": ("video", "caseforge-film.mp4", "caseforge-film.jpg", 1920, 1080, "CaseForge film with sound, 4 minutes 40 seconds. Captions can be switched on", "How weak tests get caught, in under five minutes. The figures come from recorded runs. Turn the sound on, or switch on captions"),
 "memorylab": ("video", "memorylab-demo.mp4", "memorylab.jpg", 1440, 1080, "MemoryLab walkthrough, 39 seconds, with made-up data", "The real thing, in 39 seconds"),
}


def case(i, p):
    n, pid = P[(i + 1) % len(P)], p["id"]
    a, b = PAIR[pid]
    kind, title, hint, note = GAME[pid]
    head, ex = TRACE[pid]
    links = [("Follow it step by step", "#trace"), ("Try it", "#play")] + ([("Code", p["code"])] if p["code"] else [])
    rail = "".join(f'<li><a href="#s{k}">{h}</a></li>' for k, (h, _) in enumerate(p["system"]))
    steps = "".join(f'<li id="s{k}" class="step"><p class="huge">{e}</p><div><h3>{h}</h3><p>{t}</p></div></li>' for k, ((h, t), e) in enumerate(zip(p["system"], ex)))
    res = "".join(f'<div><b class="huge">{x}</b><p>{t}</p>{f"""<a href="{u}">{l}</a>""" if u else "<span>Private repo. I can show you</span>"}</div>' for x, t, u, l in p["results"])
    build = "".join(f"<div><dt>{h}</dt><dd>{t}</dd></div>" for h, t in p["build"])
    tests = "".join(f"<div><dt>{h}</dt><dd>{t}</dd></div>" for h, t in p["tests"])
    media = ""
    if pid in MEDIA:
        t, src, poster, w, h, alt, capt = MEDIA[pid]
        tag = f'<div class="film"><video controls playsinline preload="none" width="{w}" height="{h}" poster="{poster}" aria-label="{alt}"><source src="{src}" type="video/mp4">{TRACKS.get(pid, "")}</video><button type="button" hidden>{PLAY[pid]}</button></div>' if t == "video" else f'<img src="{src}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
        media = f'<figure class="media">{tag}<figcaption>{capt}</figcaption></figure>'
    code = f'<a href="{p["code"]}">Read the code on GitHub</a>' if p["code"] else '<a href="contact.html">The code is private. Ask me for a walkthrough</a>'
    body = f'''<section class="duo top"><div class="half said"><div><a class="back" href="projects.html#{pid}">All projects</a><h1 class="huge">{p["name"]}</h1></div><div><small>The AI says</small><p class="huge">{a}</p></div></div><div class="half found"><div><p class="lead">{p["line"]}</p>{go(*links)}</div><div><small>{p["name"]} finds</small><p class="huge">{b}</p></div></div></section>
<p class="why huge">{p["problem"]}</p>
<section class="trace" id="trace"><div class="rail"><h2>{head}</h2><ol>{rail}</ol><p class="fine">A made-up example. The parts are real.</p></div><ol class="steps">{steps}</ol></section>
<section class="play" id="play"><div><h2 class="huge">{title}</h2><p class="lead">{hint}</p>{f'<p class="fine">{note}</p>' if note else ""}</div><div class="box" data-game="{kind}"><noscript>This part needs JavaScript.</noscript></div></section>
<section class="results"><h2>What it found</h2><div class="nums">{res}</div><p class="limit"><b>What this can't prove.</b> {p["limits"]}</p></section>
{media}
<section class="eng"><div><h2>Decisions that mattered</h2><dl>{build}</dl></div><div><h2>How I test it</h2><dl>{tests}</dl></div><p class="tech"><b>Built with</b> {", ".join(p["tech"])}. {code}</p></section>
<a class="led next p-{n["id"]}" href="{n["id"]}.html"><span class="half said"><span>Next project</span><span class="mid">{MISTAKE[n["id"]]}</span></span><span class="half found"><span class="nm">{n["name"]}</span><span class="mid">{PAIR[n["id"]][1]}</span></span></a>'''
    page(pid, f'{p["name"]} | Rushit Patel', p["hook"] + ".", body, "projects", pid, footer=False)


for i, p in enumerate(P):
    case(i, p)

# ---------- experience ----------
rows = "".join(f'<div class="duo qa"><h2 class="half said huge">{q}</h2><p class="half found">{t}</p></div>' for q, t in zip(SIGMA, JOBS[0]))
def short(title, where, when, items):
    return f'<details class="old"><summary><b>{title}</b><span>{where}</span><span>{when}</span></summary><ul>{"".join(f"<li>{t}</li>" for t in items)}</ul></details>'
page("experience", "Experience | Rushit Patel", "Rushit Patel's work experience in AI QA, and his education.",
     f'''<section class="intro"><h1 class="huge">At Sigma AI, I tested AI before it reached people</h1><p class="lead">AI QA Engineer. Sigma AI, London, UK. Jul 2024 to Oct 2026</p></section>{rows}
<section class="eng"><div><h2>Before that</h2>{short("Transcriber", "Sigma AI, London, UK", "Mar 2024 to Jun 2024", JOBS[1])}{short("Event Coordinator", "Soho House &amp; Co, London, UK", "May 2023 to Mar 2024", JOBS[2])}</div><div><h2>Education</h2><dl><div><dt>MSc Manufacturing Management</dt><dd>University of Hertfordshire, 2021 to 2022. Commendation</dd></div><div><dt>BEng Mechanical Engineering</dt><dd>Gujarat Technological University, 2015 to 2019. First Class</dd></div></dl></div></section>''')

# ---------- skills ----------
cols = [(p["name"], p["id"]) for p in P] + [("Sigma AI", "ink")]
head = "".join(f'<th scope="col"><a href="{i if i != "ink" else "experience"}.html"><span>{n}</span></a></th>' for n, i in cols)
trs = ""
for skill, cells in MAP:
    tds = "".join(f'<td><button type="button" class="p-{i}" data-t="{escape(cells[c])}" data-w="{n}" aria-label="{skill}, {n}: {escape(cells[c])}"></button></td>' if c in cells else "<td></td>" for c, (n, i) in enumerate(cols))
    trs += f'<tr><th scope="row">{skill}</th>{tds}</tr>'
page("skills", "Skills | Rushit Patel", "Rushit Patel's skills in AI testing, test automation and delivery, and where he used each one.",
     f'''<section class="intro"><h1 class="huge">Skills, only where I've used them</h1></section>
<section class="map"><div class="read p-vericore" aria-live="polite"><b>{MAP[0][0]}, VeriCore</b><span class="huge">{MAP[0][1][0]}</span></div><table><caption class="skip">Where each skill was used</caption><thead><tr><td></td>{head}</tr></thead><tbody>{trs}</tbody></table></section>
<section class="eng"><div><h2>I also work with</h2><p class="also">{", ".join(ALSO)}</p></div><div><h2>Certificates</h2><dl><div><dt>Agentic AI Certified Foundations Associate</dt><dd>AI agents</dd></div><div><dt>Google Data Analytics Professional Certificate</dt><dd>Data analysis</dd></div><div><dt>Lean Six Sigma Yellow Belt</dt><dd>Process and quality</dd></div></dl></div></section>''')

# ---------- contact ----------
page("contact", "Contact | Rushit Patel", "How to reach Rushit Patel about QA, test automation and AI testing roles.",
     f'''<section class="intro"><h1 class="huge">I'm looking for QA, test automation and AI testing roles</h1><p class="lead">I'm based in India.</p></section><div class="ways"><a href="mailto:{MAIL}"><small>Email</small><span class="huge">{MAIL}</span></a><a href="{LI}"><small>LinkedIn</small><span class="huge">rushitmpatel</span></a><a href="{GH}"><small>GitHub</small><span class="huge">rushitpatel100-oss</span></a><a href="cv.html"><small>CV</small><span class="huge">Read or download</span></a></div><div class="go pad"><button type="button" data-copy="{MAIL}">Copy email</button></div>''', footer=False)

# ---------- CV ----------
def cvjob(t, w, d, items): return f'<article><h3>{t}<span>{d}</span></h3><p>{w}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></article>'
cvp = "".join(f'<article><h3>{p["name"]}</h3><p>{p["line"]} <i>{", ".join(p["tech"])}</i></p></article>' for p in P)
page("cv", "CV | Rushit Patel", "The CV of Rushit Patel, AI QA engineer.",
     f'''<div class="cvbar">{go(("Open as a PDF", "Rushit-Patel-CV.pdf"))}</div><section class="cv"><header><h1>Rushit Patel</h1><p>AI QA Engineer. India</p><p><a href="mailto:{MAIL}">{MAIL}</a>, <a href="{LI}">linkedin.com/in/rushitmpatel</a>, <a href="https://rushitpatel100-oss.github.io">rushitpatel100-oss.github.io</a></p></header>
<h2>Experience</h2>{cvjob("AI QA Engineer", "Sigma AI, London, UK", "Jul 2024 to Oct 2026", JOBS[0])}{cvjob("Transcriber", "Sigma AI, London, UK", "Mar 2024 to Jun 2024", JOBS[1])}{cvjob("Event Coordinator", "Soho House &amp; Co, London, UK", "May 2023 to Mar 2024", JOBS[2])}
<h2>Projects</h2>{cvp}
<h2>Skills</h2><p>LLM and RAG evaluation, prompt testing, red teaming, prompt injection, DeepEval, Ragas, Promptfoo, Playwright, Selenium, pytest, Page Object Model, REST, GraphQL, Python, JavaScript, SQL, Git, GitHub Actions (CI/CD), Docker, AWS Lambda, SQS</p>
<h2>Education and certificates</h2><article><h3>MSc Manufacturing Management, Commendation<span>2021 to 2022</span></h3><p>University of Hertfordshire</p></article><article><h3>BEng Mechanical Engineering, First Class<span>2015 to 2019</span></h3><p>Gujarat Technological University</p></article><p>Agentic AI Certified Foundations Associate. Google Data Analytics Professional Certificate. Lean Six Sigma Yellow Belt.</p></section>''')

page("404", "Page not found | Rushit Patel", "This page does not exist.",
     f'<section class="intro"><h1 class="huge">This page doesn\'t exist</h1><p class="lead">The link may be old or mistyped.</p>{go(("Go home", "index.html"), ("See the projects", "projects.html"))}</section>')
