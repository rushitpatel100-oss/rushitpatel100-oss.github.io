"""Writes every page of the site. The words are in content.py. After an edit, run: python3 build.py"""
import pathlib, re
from html import escape
from content import *
here = pathlib.Path(__file__).parent
ICON = (here / "parts/icon.txt").read_text().strip().replace("%230a302c", "%230b0d12").replace("%23ffd54a", "%23fff")
JOBS = [[re.sub(r"<[^>]+>", "", x) for x in re.findall(r"<li>(.*?)</li>", j)] for j in (here / "parts/jobs.html").read_text().split("<article>")[1:]]
MENU = [("projects", "Projects"), ("experience", "Experience"), ("skills", "Skills"), ("cv", "CV"), ("contact", "Contact")]
BY = {p["id"]: p for p in P}


def claim(text, url=None, label="Source", mine="My own account"):
    """A statement that the Show the proof switch can check."""
    src = f'<a class="src" href="{url}">{label}</a>' if url else f'<span class="src">{mine}</span>'
    return f'<span class="cl{"" if url else " mine"}"><span class="ct">{text}</span>{src}</span>'


def go(*links):
    return '<div class="go">' + "".join(f'<a{" class=main" if i == 0 else ""} href="{u}">{t}</a>' for i, (t, u) in enumerate(links)) + "</div>"


def page(name, title, desc, body, theme="base", section=None, footer=True):
    nav = "".join(f'<a href="{f}.html"' + (' aria-current="page"' if f == name else ' class="on"' if f == section else "") + f">{t}</a>" for f, t in MENU)
    old = '<script>const old=location.hash.slice(1);if(["projects","experience","skills","contact"].includes(old))location.replace(old+".html")</script>\n' if name == "index" else ""
    foot = f'''<footer class="p-dark"><div class="in"><p class="say1">Have an AI that needs checking?</p><a class="mailto" href="mailto:{MAIL}">{MAIL}</a><div class="go"><button type="button" data-copy="{MAIL}">Copy email</button><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a><a href="cv.html">CV</a></div></div></footer>''' if footer else ""
    (here / f"{name}.html").write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">{'<base href="/">' if name == "404" else ""}
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width">
<link rel="icon" href="{ICON}">
<link rel="preload" href="newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<script>try{{if(sessionStorage.proof==="1")document.documentElement.classList.add("proof")}}catch{{}}</script>
{old}</head>
<body class="p-{theme}">
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><nav class="in" aria-label="Main"><a class="name" href="index.html">Rushit Patel</a><div class="links">{nav}</div><button type="button" class="proofbtn" aria-pressed="false"><i aria-hidden="true"></i>Show the proof</button></nav></header>
<main id="main">
{body}
</main>
{foot}
<div class="tally" role="status"></div>
<script src="play.js"></script>
</body></html>
''')


# ---------- evidence panels ----------
VISUAL = {
 "vericore": '''<div class="v"><small>A hotel chatbot's answer, checked</small><p><span>Check-in starts at 3 pm.</span><em>Matches the facts</em></p><p class="no"><span><s>Breakfast is included.</s></span><em>Made up. The facts say it costs extra</em></p><p><span>Parking is free for guests.</span><em>Matches the facts</em></p></div>''',
 "agentqa": '''<div class="v"><small>The agent says</small><p class="xl"><span>“Your refund is done.”</span></p><small>The database says</small><p class="xl no"><span>0 refunds</span><em>Release blocked</em></p></div>''',
 "caseforge": '''<div class="v"><small>A bug planted in the checkout code</small><pre><i>-</i> if subtotal &gt;= 10_000:
<b>+</b> if subtotal &gt; 10_000:
      subtotal -= subtotal // 10</pre><p class="no"><span>An order of exactly $100</span><em>The tests caught it</em></p></div>''',
 "memorylab": '''<div class="v"><small>One fact, two versions</small><p class="old"><span><s>The party is in the Maple Room</s></span><em>Kept in the history</em></p><p class="xl"><span>The party is in the Cedar Room</span><em>Current</em></p><p><span>Bring the projector</span><em>Not affected</em></p></div>''',
 "ticket-triage": '''<div class="v"><small>Picking the right team, as a macro F1 score</small><div class="meter"><span>Simple model</span><i style="--w:64.9%"></i><b>0.65</b></div><div class="meter dim"><span>DistilBERT</span><i style="--w:55%"></i><b>0.55</b></div><p><span>Less than 60% sure?</span><em>A person decides</em></p></div>''',
}
GAME = {
 "vericore": ("lie", "Spot the false claim", "A chatbot makes three claims. One isn't in the facts. Which?", ""),
 "agentqa": ("agent", "Test the agent", "Choose a test, then compare what it says with what it did.", "Example chats, written for this page."),
 "caseforge": ("bug", "Plant a bug", "Add a bug to this checkout. Do the tests notice?", "A small copy of the idea. These tests really run, in your browser."),
 "memorylab": ("memory", "Update its memory", "Give it a new fact and decide what it keeps.", "A small copy of the idea, with made-up notes."),
 "ticket-triage": ("sort", "Route the tickets", "Five tickets, four teams. Where does each one go?", "Tickets written for this page."),
}
MEDIA = {
 "vericore": ("video", "vericore-demo.mp4", "vericore.jpg", 1600, 900, "VeriCore demo with captions, just under two minutes"),
 "agentqa": ("img", "agentqa.jpg", None, 1600, 666, "AgentQA dashboard: the release is blocked until its evidence is checked again, with four recorded results that passed"),
 "caseforge": ("img", "caseforge.jpg", None, 1400, 855, "CaseForge report: 100% branch coverage, 100% mutation score, 10 test cases and 1 bug found"),
 "memorylab": ("video", "memorylab-demo.mp4", "memorylab.jpg", 1440, 1080, "MemoryLab walkthrough, 39 seconds, with made-up data"),
}


# ---------- home ----------
def answer(k, sentences):
    n, out = 0, []
    full = [s if isinstance(s, tuple) else (s, None, None) for s in sentences]
    sentences = [s[0] for s in full]
    words = sum(len(re.sub(r"\[[^|]*\|([^\]]*)\]", "x", s).split()) for s in sentences)
    for j, (s, url, label) in enumerate(full):
        src = f'<a class="src" href="{url}">{label}</a>' if url else '<span class="src">My own account</span>'
        cl = "s cl" if url else "s cl mine"
        def words_of(text):
            nonlocal n
            r = []
            for w in text.split():
                r.append(f'<span class="w" style="--i:{n}">{w}</span>'); n += 1
            return " ".join(r)
        parts = re.split(r"\[([^|]*)\|([^\]]*)\]", s)
        d = f"--d:{words * .045 + .5 + j * .55:.2f}s"
        if len(parts) == 1:
            out.append(f'<span class="{cl}"><span class="t" style="{d}">{words_of(s)}</span>{src}</span>')
        else:
            a = words_of(parts[0])
            fix = f'<span class="fix"><del>{words_of(parts[1])}</del><ins>{parts[2]}</ins></span>'
            tail = parts[3].strip()
            glue = "" if tail == "." else " "
            out.append(f'<span class="{cl} fixed" style="{d}">{a} {fix}{glue}{words_of(tail)}{src}</span>')
    return f'<p class="answer" id="a{k}"{" hidden" if k else ""}>' + " ".join(out) + "</p>"


qs = "".join(f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}" aria-controls="a{k}">{q}</button>' for k, (q, _) in enumerate(ANSWERS))
hero = f'''<section class="hero0"><div class="in"><h1 class="skip">Rushit Patel, AI QA engineer</h1>
<div class="asks" role="group" aria-label="Ask about Rushit">{qs}</div>
<div class="answers" aria-live="polite">{"".join(answer(k, s) for k, (_, s) in enumerate(ANSWERS))}</div>
<div class="under"><p class="key"><span class="ok">Checked, and true</span><span class="ko">Made up, and corrected</span></p><p class="note">These answers are scripted. I planted one mistake in each to show what I do.</p></div>
{go(("See the projects", "projects.html"), ("CV", "cv.html"), ("GitHub", GH), ("LinkedIn", LI))}</div></section>'''

rows = "".join(f'''<details class="row p-{p["id"]}" name="q"{" open" if i == 0 else ""}><summary><span class="in"><b>{p["q"]}</b><span>{p["name"]}</span></span></summary><div class="in open"><div><p class="hook">{p["hook"]}</p><p class="lead">{p["line"]}</p>{go(("Read the case study", p["id"] + ".html"), ("Try it", p["id"] + ".html#play"))}</div>{VISUAL[p["id"]]}</div></details>''' for i, p in enumerate(P))


def coverage():
    cols = [(p["name"], p["id"]) for p in P] + [("Sigma AI", "sigma")]
    head = "".join(f'<th scope="col"><span>{f"""<a href="{i}.html">{n}</a>""" if i != "sigma" else f"""<a href="experience.html">{n}</a>"""}</span></th>' for n, i in cols)
    body = ""
    for r, (skill, cells) in enumerate(MAP):
        tds = "".join(f'<td><button type="button" class="p-{i}" data-t="{escape(cells[c])}" data-w="{n}" aria-label="{skill}, {n}: {escape(cells[c])}"></button></td>' if c in cells else "<td></td>" for c, (n, i) in enumerate(cols))
        body += f'<tr><th scope="row">{skill}</th>{tds}</tr>'
    return f'''<div class="map"><table><caption class="skip">Where each skill was used</caption><thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table><p class="read" aria-live="polite"><b>Evaluating LLMs, VeriCore</b><span>Checks each sentence of an answer against trusted facts</span></p></div>'''


page("index", "Rushit Patel, AI QA engineer", "Rushit Patel is an AI QA engineer who tests chatbots and AI agents. See five projects, with the proof.",
     hero + f'''<section class="rows"><div class="in head"><h2>Five questions I ask every AI</h2><p>Each one became a project.</p></div>{rows}</section>
<section class="band"><div class="in"><div class="head"><h2>Skills, and where I used them</h2><p>Testers call this a coverage map. Pick a square to see how I used it.</p></div>{coverage()}</div></section>
<section class="band rule"><div class="in split"><h2>Where I learned it</h2><div><p class="where">AI QA Engineer, Sigma AI<span>Jul 2024 to Oct 2026</span></p><p class="big">{claim("I tested AI features before release: whether answers were true, whether agents behaved, and whether anything broke.")}</p>{go(("See my experience", "experience.html"), ("Read my CV", "cv.html"))}</div></div></section>''')

# ---------- projects, one at a time ----------
tabs = "".join(f'<a href="#{p["id"]}">{p["name"]}</a>' for p in P)
panels = "".join(f'''<section class="panel p-{p["id"]}" id="{p["id"]}" aria-label="{p["name"]}"><div class="in"><div><p class="hook">{p["q"]}</p><h2>{p["name"]}</h2><p class="lead">{p["line"]}</p>{go(("Read the case study", p["id"] + ".html"), ("Try it", p["id"] + ".html#play"))}</div>{VISUAL[p["id"]]}</div></section>''' for p in P)
page("projects", "Projects | Rushit Patel", "Five projects for testing chatbots and AI agents, by Rushit Patel.",
     f'<h1 class="skip">Projects</h1><div class="picker"><nav class="tabs in" aria-label="Choose a project">{tabs}</nav>{panels}<div class="arrows in"><button type="button" data-step="-1">Previous</button><span id="count"></span><button type="button" data-step="1">Next</button></div></div>')


# ---------- case studies ----------
def case(i, p):
    n = P[(i + 1) % len(P)]
    kind, title, hint, note = GAME[p["id"]]
    links = [("Try it", "#play")] + ([("Code on GitHub", p["code"])] if p["code"] else [])
    nodes = "".join(f'<li><button type="button" aria-pressed="{"true" if k == 0 else "false"}" data-t="{escape(t)}"><span>{h}</span></button></li>' for k, (h, t) in enumerate(p["system"]))
    listed = "".join(f"<li><b>{h}.</b> {t}</li>" for h, t in p["system"])
    build = "".join(f"<div><h3>{h}</h3><p>{t}</p></div>" for h, t in p["build"])
    tests = "".join(f"<div><dt>{h}</dt><dd>{t}</dd></div>" for h, t in p["tests"])
    res = "".join(f'<div>{claim(f"<b>{a}</b>", u, l, "Private repo. I can show you")}<p>{t}</p></div>' for a, t, u, l in p["results"])
    media = ""
    if p["id"] in MEDIA:
        t, src, poster, w, h, alt = MEDIA[p["id"]]
        tag = f'<video controls playsinline preload="none" width="{w}" height="{h}" poster="{poster}" aria-label="{alt}"><source src="{src}" type="video/mp4"></video>' if t == "video" else f'<img src="{src}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
        media = f'<section class="band media"><div class="in">{tag}</div></section>'
    code = go(("Code on GitHub", p["code"])) if p["code"] else '<p class="lead">The code is private. I\'m happy to walk you through it.</p>' + go(("Ask for a walkthrough", "contact.html"))
    body = f'''<section class="top"><div class="in"><div><a class="back" href="projects.html#{p["id"]}">All projects</a><h1>{p["name"]}</h1><p class="hook">{p["hook"]}</p><p class="lead">{p["line"]}</p>{go(*links)}</div>{VISUAL[p["id"]]}</div></section>
<section class="band"><div class="in split"><h2>Problem</h2><p class="state">{p["problem"]}</p></div></section>
<section class="band wash" id="play"><div class="in split"><div><h2>{title}</h2><p class="hint">{hint}</p>{f'<p class="note">{note}</p>' if note else ""}</div><div class="box" data-game="{kind}"><noscript>This part needs JavaScript.</noscript></div></div></section>
<section class="band"><div class="in"><div class="head"><h2>How it's built</h2><p>Pick a part to see what it does.</p></div><div class="sys"><ol class="nodes">{nodes}</ol><p class="desc" aria-live="polite">{p["system"][0][1]}</p><button type="button" class="run">Run it from start to finish</button><noscript><ul>{listed}</ul></noscript></div>
<h2 class="mid">Decisions that mattered</h2><div class="three">{build}</div></div></section>
{media}
<section class="band"><div class="in split"><h2>How it's tested</h2><dl class="tests">{tests}</dl></div></section>
<section class="band color"><div class="in"><h2>Results</h2><div class="nums">{res}</div><div class="split lim"><h3>What it can't tell you</h3><p>{p["limits"]}</p></div><div class="split lim"><h3>Built with</h3><div><p>{", ".join(p["tech"])}</p>{code}</div></div></div></section>
<a class="next p-{n["id"]}" href="{n["id"]}.html"><span class="in"><small>Next question</small><b>{n["q"]}</b><span>{n["name"]}</span></span></a>'''
    page(p["id"], f'{p["name"]} | Rushit Patel', p["hook"] + ".", body, p["id"], "projects", footer=False)


for i, p in enumerate(P):
    case(i, p)

# ---------- experience ----------
duties = "".join(f'<div><dt>{h}</dt><dd>{claim(t)}</dd></div>' for h, t in zip(SIGMA, JOBS[0]))
def short(title, where, when, items):
    return f'<details class="old"><summary><span><b>{title}</b>{where}</span><span>{when}</span></summary><ul>{"".join(f"<li>{claim(t)}</li>" for t in items)}</ul></details>'
page("experience", "Experience | Rushit Patel", "Rushit Patel's work experience in AI QA, and his education.",
     f'''<section class="plain"><div class="in"><h1>Experience</h1></div></section>
<section class="band first"><div class="in split"><div class="stick"><h2>AI QA Engineer</h2><p class="where">Sigma AI, London, UK<span>Jul 2024 to Oct 2026</span></p></div><dl class="tests long">{duties}</dl></div></section>
<section class="band wash"><div class="in split"><h2>Before that</h2><div>{short("Transcriber", "Sigma AI, London, UK", "Mar 2024 to Jun 2024", JOBS[1])}{short("Event Coordinator", "Soho House &amp; Co, London, UK", "May 2023 to Mar 2024", JOBS[2])}</div></div></section>
<section class="band"><div class="in split"><h2>Education</h2><dl class="tests"><div><dt>MSc Manufacturing Management</dt><dd>University of Hertfordshire, 2021 to 2022. Commendation</dd></div><div><dt>BEng Mechanical Engineering</dt><dd>Gujarat Technological University, 2015 to 2019. First Class</dd></div></dl></div></section>''')

# ---------- skills ----------
page("skills", "Skills | Rushit Patel", "Rushit Patel's skills in AI testing, test automation and delivery, and where he used each one.",
     f'''<section class="plain"><div class="in"><h1>Skills</h1><p class="lead">Testers use a coverage map to see what has been tested, and where. This one is for me. Pick a square to see how I used it.</p></div></section>
<section class="band first"><div class="in">{coverage()}<p class="also"><b>I also work with</b> {", ".join(ALSO)}.</p></div></section>
<section class="band wash"><div class="in split"><h2>Certificates</h2><dl class="tests"><div><dt>Agentic AI Certified Foundations Associate</dt><dd>AI agents</dd></div><div><dt>Google Data Analytics Professional Certificate</dt><dd>Data analysis</dd></div><div><dt>Lean Six Sigma Yellow Belt</dt><dd>Process and quality</dd></div></dl></div></section>''')

# ---------- contact ----------
page("contact", "Contact | Rushit Patel", "How to reach Rushit Patel about QA, test automation and AI testing roles.",
     f'''<section class="plain contact"><div class="in"><h1>Contact</h1><p class="state">I'm based in India and looking for QA, test automation and AI testing roles.</p><div class="ways"><a href="mailto:{MAIL}"><small>Email</small>{MAIL}</a><a href="{LI}"><small>LinkedIn</small>linkedin.com/in/rushitmpatel</a><a href="{GH}"><small>GitHub</small>github.com/rushitpatel100-oss</a><a href="cv.html"><small>CV</small>Read or download it</a></div><div class="go"><button type="button" data-copy="{MAIL}">Copy email</button></div></div></section>''', footer=False)

# ---------- CV ----------
def cvjob(t, w, d, items): return f'<article><h3>{t}<span>{d}</span></h3><p>{w}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></article>'
cvp = "".join(f'<article><h3>{p["name"]}</h3><p>{p["line"]} <i>{", ".join(p["tech"])}</i></p></article>' for p in P)
page("cv", "CV | Rushit Patel", "The CV of Rushit Patel, AI QA engineer.",
     f'''<div class="cvbar in"><p>This is my CV as a page. Take it with you as a PDF.</p>{go(("Open the PDF", "Rushit-Patel-CV.pdf"))}</div><section class="cv"><header><h1>Rushit Patel</h1><p>AI QA Engineer. India</p><p><a href="mailto:{MAIL}">{MAIL}</a>, <a href="{LI}">linkedin.com/in/rushitmpatel</a>, <a href="https://rushitpatel100-oss.github.io">rushitpatel100-oss.github.io</a></p></header>
<h2>Experience</h2>{cvjob("AI QA Engineer", "Sigma AI, London, UK", "Jul 2024 to Oct 2026", JOBS[0])}{cvjob("Transcriber", "Sigma AI, London, UK", "Mar 2024 to Jun 2024", JOBS[1])}{cvjob("Event Coordinator", "Soho House &amp; Co, London, UK", "May 2023 to Mar 2024", JOBS[2])}
<h2>Projects</h2>{cvp}
<h2>Skills</h2><p>LLM and RAG evaluation, prompt testing, red teaming, prompt injection, DeepEval, Ragas, Promptfoo, Playwright, Selenium, pytest, Page Object Model, REST, GraphQL, Python, JavaScript, SQL, Git, GitHub Actions (CI/CD), Docker, AWS Lambda, SQS</p>
<h2>Education and certificates</h2><article><h3>MSc Manufacturing Management, Commendation<span>2021 to 2022</span></h3><p>University of Hertfordshire</p></article><article><h3>BEng Mechanical Engineering, First Class<span>2015 to 2019</span></h3><p>Gujarat Technological University</p></article><p>Agentic AI Certified Foundations Associate. Google Data Analytics Professional Certificate. Lean Six Sigma Yellow Belt.</p></section>''')

page("404", "Page not found | Rushit Patel", "This page does not exist.",
     f'<section class="plain contact"><div class="in"><h1>Page not found</h1><p class="state">The link may be old or mistyped.</p>{go(("Go home", "index.html"), ("See the projects", "projects.html"))}</div></section>')
