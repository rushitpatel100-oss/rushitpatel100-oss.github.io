"""Writes every page of the site. Edit the text here, then run: python3 build.py"""
import pathlib
here = pathlib.Path(__file__).parent
GH = "https://github.com/rushitpatel100-oss"
LI = "https://www.linkedin.com/in/rushitmpatel"
MAIL = "rushitpatel100@gmail.com"
ICON = (here / "parts/icon.txt").read_text().strip()
MENU = [("projects", "Projects"), ("experience", "Experience"), ("skills", "Skills"), ("contact", "Contact")]

# What each project does, shown as a small piece of evidence
VISUAL = {
 "vericore": '''<div class="v"><small>A hotel chatbot's answer, checked</small>
<p><span>Check-in starts at 3 pm.</span><em>Matches the facts</em></p>
<p class="no"><span><mark>Breakfast is included.</mark></span><em>Made up. The facts say it costs extra</em></p>
<p><span>Parking is free for guests.</span><em>Matches the facts</em></p></div>''',
 "agentqa": '''<div class="v"><small>The agent says</small><p class="xl"><span>“Your refund is done.”</span></p>
<small>The database says</small><p class="xl no"><span><mark>0 refunds</mark></span><em>Release blocked</em></p></div>''',
 "caseforge": '''<div class="v code"><small>pricing.py, with a planted bug</small><pre><i>-</i> if subtotal &gt;= 10_000:
<b>+</b> if subtotal &gt; 10_000:
      subtotal -= subtotal // 10</pre><p class="no"><span><mark>An order of exactly $100</mark></span><em>The tests caught it</em></p></div>''',
 "memorylab": '''<div class="v"><small>One fact, two versions</small><p class="old"><span><s>The party is in the Maple Room</s></span><em>Kept in the history</em></p>
<p class="xl"><span>The party is in the Cedar Room</span><em>Current</em></p><p><span>Bring the projector</span><em>Not affected</em></p></div>''',
 "ticket-triage": '''<div class="v"><small>Which team should get the ticket?</small><div class="meter"><span>Simple model</span><i style="width:64.9%"></i><b>0.65</b></div>
<div class="meter dim"><span>DistilBERT</span><i style="width:55%"></i><b>0.55</b></div><p><span>Macro F1 score</span><em>1 is perfect</em></p></div>''',
}


HOME = '''<div class="v"><small>An airline chatbot's answer, checked</small>
<p><span>Your cabin bag can weigh up to 7 kg.</span><em>Matches the facts</em></p>
<p class="no xl"><span><mark>Changing your flight is free.</mark></span><em>Made up. The facts say there is a fee</em></p>
<p><span>Online check-in opens 48 hours before.</span><em>Matches the facts</em></p></div>'''


def page(name, title, desc, top, body, section=None, theme="base", footer=True):
    links = "".join(
        f'<a href="{f}.html"' + (' aria-current="page"' if f == name else ' class="on"' if f == section else "") + f">{t}</a>"
        for f, t in MENU)
    end = f'''<footer><div class="in"><h2>Let's test your AI before launch</h2>{go(("Contact me", "contact.html"), ("LinkedIn", LI), ("GitHub", GH))}</div></footer>''' if footer else ""
    old = "" if name != "index" else '''<script>
// Old links such as /#skills now open the page of that name.
const old=location.hash.slice(1);if(["projects","experience","skills","contact"].includes(old))location.replace(old+".html")
</script>
'''
    (here / f"{name}.html").write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">{'<base href="/">' if name == "404" else ""}
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="style.css">
{old}</head>
<body class="p-{theme}">
<a class="skip" href="#main">Skip to content</a>
<div class="bar"><nav class="in" aria-label="Main"><a class="name" href="index.html"{' aria-current="page"' if name == "index" else ""}>Rushit Patel</a>{links}</nav></div>
{top}
<main id="main">
{body}
</main>
{end}
<script src="play.js"></script>
</body></html>
''')


def go(*links):
    return '<div class="go">' + "".join(f'<a{" class=main" if i == 0 else ""} href="{u}">{t}</a>' for i, (t, u) in enumerate(links)) + "</div>"


def chips(*names):
    return '<ul class="chips">' + "".join(f"<li>{n}</li>" for n in names) + "</ul>"


def video(src, poster, w, h, label):
    return f'<section class="band dark"><div class="in"><h2>Watch it work</h2><video controls playsinline preload="none" width="{w}" height="{h}" poster="{poster}" aria-label="{label}"><source src="{src}" type="video/mp4"></video></div></section>'


def shot(src, w, h, alt):
    return f'<section class="band dark"><div class="in"><h2>See the real thing</h2><img src="{src}" width="{w}" height="{h}" alt="{alt}"></div></section>'


def game(kind, title, hint, note=""):
    n = f'<p class="note">{note}</p>' if note else ""
    return f'<section class="band tint" id="play"><div class="in"><div class="ask"><h2>{title}</h2><p>{hint}</p></div><div class="box" data-game="{kind}"><noscript>This part needs JavaScript.</noscript></div>{n}</div></section>'


def bars(label, rows):
    return f'<div><h3>{label}</h3>' + "".join(f'<div class="b"><span>{n}</span><i{"" if best else " class=a"} style="width:{w}%">{t}</i></div>' for n, w, t, best in rows) + "</div>"


LIE = lambda: game("lie", "Spot the false claim", "A chatbot makes three claims. <b>One isn't in the facts.</b> Which?")

# hook: a few words. line: one sentence. steps: what it does, in three goes. big: the number to remember.
P = [
 dict(id="vericore", name="VeriCore", hook="Finds what a chatbot makes up",
  line="It checks <b>every sentence</b> a chatbot says against facts you trust.",
  play=LIE(), cta="Try it",
  show=video("vericore-demo.mp4", "vericore.jpg", 1600, 900, "VeriCore demo video with captions, just under two minutes"),
  steps=[("Ask", "It has whole conversations with your chatbot, and repeats questions to catch rare slips."), ("Check", "A built-in AI compares each sentence with your facts."), ("Compare", "You see which version of the chatbot is better, in one report.")],
  big=[("380+", "API tests on every change"), ("45", "browser tests"), ("3", "browsers")],
  tech=["Python", "FastAPI", "PostgreSQL", "Next.js", "TypeScript", "Docker", "Playwright"], links=[("Ask me for a walkthrough", "contact.html")], small="The code is private. I'm happy to show it in an interview."),
 dict(id="agentqa", name="AgentQA", hook="Checks what an AI agent really did",
  line="An AI agent can say “refund done” when <b>nothing happened</b>. This checks the database.",
  play=game("agent", "Test the agent", "Choose a test. Compare <b>what it says</b> with <b>what it did</b>.", "Example chats, written for this page."), cta="Try it",
  show=shot("agentqa.jpg", 1600, 666, "AgentQA dashboard: the release is blocked until its evidence is checked again, with four recorded results that passed"),
  steps=[("Attack", "It hits a sample refund agent with misuse, broken tools and planted bugs."), ("Look", "It reads the real database and every step the agent took."), ("Block", "If the evidence is missing or old, the release stops.")],
  big=[("31", "safety scenarios passed"), ("11", "faults recovered from"), ("17/17", "planted bugs caught")],
  tech=["Python", "FastAPI", "SQLite", "GitHub Actions", "Ollama"], links=[("See the code", GH + "/AgentQA")], small="Results from the recorded baseline. All test data is synthetic."),
 dict(id="caseforge", name="CaseForge", hook="Writes tests, then proves they work",
  line="An AI agent writes Python tests. Then it <b>plants bugs</b> to see if the tests notice.",
  play=game("bug", "Plant a bug", "Choose a bug to add to this checkout. <b>Do the tests notice?</b>", "A small copy of the idea. The tests really run, here in your browser."), cta="Try it",
  show=shot("caseforge.jpg", 1400, 855, "CaseForge report: 100% branch coverage, 100% mutation score, 10 test cases and 1 bug found"),
  steps=[("Read", "It works out the right answers from the requirements, before it sees the code."), ("Write", "It writes the tests and runs them."), ("Prove", "Plain code plants bugs. Tests that miss them get sent back.")],
  big=[("56.5%", "of bugs caught by the first version"), ("100%", "caught by the final version")],
  tech=["Python", "pytest", "Claude API", "Ollama", "Docker"], links=[("See the code", GH + "/caseforge")], small="Figures from the built-in demo. The AI's replies are scripted and the test runs are real."),
 dict(id="memorylab", name="MemoryLab", hook="AI memory that you control",
  line="Plans change. It spots <b>what's different</b>, and you decide what to keep.",
  play=game("memory", "Update its memory", "Give it a new fact. <b>You decide</b> what it keeps.", "A small copy of the idea, with made-up notes."), cta="Try it",
  show=video("memorylab-demo.mp4", "memorylab.jpg", 1440, 1080, "MemoryLab walkthrough video, 39 seconds, with made-up data"),
  steps=[("Tell", "You give it a new fact. It runs on your own computer."), ("Decide", "It suggests: add, replace or ignore. You say yes or no."), ("Ask", "Every answer shows the notes it came from.")],
  big=[("10,001 to 1", "texts processed for a repeat search")],
  tech=["Python", "Streamlit", "SQLite", "Ollama", "Playwright"], links=[("See the code and experiments", GH + "/MemoryLab")], small="From a test with 10,000 made-up records. It counts work saved, not speed. The write-up includes the experiments that failed."),
 dict(id="ticket-triage", name="Ticket Triage AI", hook="Sends support tickets to the right team",
  line="I compared a neural model with a simple one. <b>The simple one won two of three tasks.</b>",
  play=game("sort", "Route the tickets", "Five tickets, four teams. <b>Where does each one go?</b>", "Tickets written for this page."), cta="Try it",
  show='<section class="band dark"><div class="in"><h2>Simple model vs DistilBERT</h2><div class="charts">'
   + bars("Which team?", [("Simple", 64.9, "0.65", 1), ("DistilBERT", 55, "0.55", 0)])
   + bars("How urgent?", [("Simple", 67.5, "0.68", 1), ("DistilBERT", 65.4, "0.65", 0)])
   + bars("What type?", [("Simple", 87.9, "0.88", 0), ("DistilBERT", 90.4, "0.90", 1)])
   + '</div><p class="note">Macro F1 score on 2,375 test tickets, where 1 is perfect. Simple means TF-IDF with logistic regression.</p></div></section>',
  steps=[("Read", "It reads the ticket, like a person on a help desk would."), ("Sort", "It picks the team, the urgency and the type."), ("Ask", "Less than 60% sure? It goes to a human.")],
  big=[("23,748", "tickets after removing copies")],
  tech=["Python", "Hugging Face", "scikit-learn", "Gradio"], links=[("See the code and results", GH + "/ticket-triage-ai")], small="The tickets are synthetic."),
]
NAMES = {p["id"]: p["name"] for p in P}

for i, p in enumerate(P):
    n = P[(i + 1) % len(P)]
    top = f'''<header class="hero"><div class="in"><div><a class="back" href="projects.html#{p["id"]}">&larr; All projects</a><h1>{p["name"]}</h1><p class="hook">{p["hook"]}</p><p class="lead">{p["line"]}</p>{go((p["cta"], "#play"), *[l for l in p["links"] if l[1].startswith("http")])}</div>{VISUAL[p["id"]]}</div></header>'''
    steps = '<section class="band"><div class="in"><h2>How it works</h2><ol class="steps">' + "".join(f"<li><b>{a}</b>{t}</li>" for a, t in p["steps"]) + "</ol></div></section>"
    big = '<section class="band color"><div class="in"><div class="nums">' + "".join(f"<div><b>{a}</b>{t}</div>" for a, t in p["big"]) + f'</div><p class="note">{p["small"]}</p><h2 class="built">Built with</h2>{chips(*p["tech"])}{go(*p["links"])}</div></section>'
    nxt = f'<a class="next p-{n["id"]}" href="{n["id"]}.html"><span class="in"><span><small>Next project</small><b>{n["name"]}</b>{n["hook"]}</span>{VISUAL[n["id"]]}</span></a>'
    page(p["id"], f'{p["name"]} | Rushit Patel', p["hook"] + ".", top, p["play"] + p["show"] + steps + big + nxt, "projects", p["id"], footer=False)

# Projects: one at a time, each filling the screen
tabs = "".join(f'<a class="p-{p["id"]}" href="#{p["id"]}">{p["name"]}</a>' for p in P)
panels = "".join(f'''<section class="panel p-{p["id"]}" id="{p["id"]}" aria-label="{p["name"]}"><div class="in"><div><h2>{p["name"]}</h2><p class="hook">{p["hook"]}</p><p class="lead">{p["line"]}</p>{go((p["cta"], p["id"] + ".html#play"), ("Open project", p["id"] + ".html"))}</div>{VISUAL[p["id"]]}</div></section>''' for p in P)
page("projects", "Projects | Rushit Patel", "Five AI testing and AI engineering projects by Rushit Patel.", "",
     f'<h1 class="skip">Projects</h1><div class="picker"><div class="tabs in" role="navigation" aria-label="Choose a project">{tabs}</div>{panels}<div class="arrows in"><button type="button" data-step="-1">&larr; Back</button><span id="count"></span><button type="button" data-step="1">Next &rarr;</button></div></div>')

tiles = "".join(f'<a class="tile p-{p["id"]}" href="{p["id"]}.html"><span><b>{p["name"]}</b>{p["hook"]}</span>{VISUAL[p["id"]]}</a>' for p in P)
page("index", "Rushit Patel, AI QA engineer", "Rushit Patel is an AI QA engineer. See five projects for testing chatbots and AI agents.",
     f'''<header class="hero home"><div class="in"><div><h1>I test AI before people rely on it</h1><p class="lead">I'm Rushit Patel, an <b>AI QA engineer</b>. I find where chatbots and AI agents go wrong, so your users don't.</p>{go(("See my projects", "projects.html"), ("LinkedIn", LI), ("GitHub", GH))}</div>{HOME}</div></header>''',
     f'<section class="band"><div class="in"><h2>Projects</h2><div class="tiles">{tiles}</div></div></section>' + LIE())

# ---------- experience ----------
jobs = (here / "parts/jobs.html").read_text().split("<article>")[1:]
def bullets(i): return jobs[i][jobs[i].index("<ul>"):jobs[i].index("</ul>") + 5]
def job(theme, when, title, where, line, tags, i):
    return f'<article class="job"><div class="when">{when}</div><div><h2>{title}</h2><p class="where">{where}</p><p class="big">{line}</p>{chips(*tags)}<details><summary>Show me the details</summary>{bullets(i)}</details></div></article>'
page("experience", "Experience | Rushit Patel", "Rushit Patel's work experience in AI QA, and his education.",
     '<header class="hero short"><div class="in"><div><h1>Experience</h1><p class="lead">The short version first. Open a job for the details.</p></div></div></header>',
     '<section class="band"><div class="in jobs">'
     + job("agentqa", "Jul 2024 to Oct 2026", "AI QA Engineer", "Sigma AI, London, UK", "I tested AI features <b>before release</b>: were the answers true, did the agent behave, did anything break?", ["LLM and RAG testing", "Playwright", "Selenium", "pytest", "CI/CD", "Prompt injection"], 0)
     + job("sky", "Mar 2024 to Jun 2024", "Transcriber", "Sigma AI, London, UK", "I <b>labelled data and judged AI answers</b> used to train models.", ["Data annotation", "AI response review", "Quality checks"], 1)
     + job("ticket-triage", "May 2023 to Mar 2024", "Event Coordinator", "Soho House &amp; Co, London, UK", "I ran <b>50+ events</b> where every detail had to be right.", ["Planning", "Problem solving", "Working across teams"], 2)
     + '</div></section><section class="band tint"><div class="in"><h2>Education</h2><div class="two"><div class="box"><h3>MSc Manufacturing Management</h3><p>University of Hertfordshire, 2021 to 2022</p><p><b>Commendation</b></p></div><div class="box"><h3>BEng Mechanical Engineering</h3><p>Gujarat Technological University, 2015 to 2019</p><p><b>First Class</b></p></div></div></div></section>')

# ---------- skills ----------
def skill(theme, title, line, names, used):
    links = "".join(f'<a class="pill p-{u}" href="{u}.html">{NAMES[u]}</a>' for u in used)
    return f'<article class="area"><h2>{title}</h2><p>{line}</p>{chips(*names)}<p class="seen">See it in {links}</p></article>'
page("skills", "Skills | Rushit Patel", "Rushit Patel's skills in AI testing, test automation and delivery, and his certificates.",
     '<header class="hero short"><div class="in"><div><h1>Skills</h1><p class="lead">Three areas, each linked to projects that show it.</p></div></div></header>',
     '<section class="band"><div class="in skills">'
     + skill("memorylab", "Testing AI", "Is it true, is it safe, and can it be tricked?", ["LLM evaluation", "RAG evaluation", "Prompt testing", "Red teaming", "Prompt injection", "DeepEval", "Ragas", "Promptfoo"], ["vericore", "agentqa"])
     + skill("caseforge", "Automating tests", "Checks that run on every change.", ["Playwright", "Selenium", "pytest", "Page Object Model", "REST", "GraphQL"], ["caseforge", "vericore"])
     + skill("sky", "Code and delivery", "Build it, check it, ship it.", ["Python", "JavaScript", "SQL", "Git", "GitHub Actions", "CI/CD", "Docker", "AWS Lambda", "SQS"], ["vericore", "agentqa"])
     + '</div></section><section class="band tint"><div class="in"><h2>Certificates</h2><div class="two three"><div class="box"><h3>Agentic AI Certified Foundations Associate</h3><p>AI agents</p></div><div class="box"><h3>Google Data Analytics Professional Certificate</h3><p>Data analysis</p></div><div class="box"><h3>Lean Six Sigma Yellow Belt</h3><p>Process and quality</p></div></div></div></section>')

page("contact", "Contact | Rushit Patel", "How to reach Rushit Patel about QA, test automation and AI testing roles.",
     f'<header class="hero"><div class="in"><div><h1>Contact</h1><p class="lead">I\'m based in India and looking for <b>QA, test automation and AI testing</b> roles.</p></div></div></header>',
     f'<section class="band"><div class="in ways"><a class="way" href="{LI}"><span><b>LinkedIn</b>Message me</span></a><a class="way" href="mailto:{MAIL}"><span><b>Email</b>{MAIL}</span></a><a class="way" href="{GH}"><span><b>GitHub</b>See my code</span></a></div></section>', footer=False)

page("404", "Page not found | Rushit Patel", "This page does not exist.",
     f'<header class="hero"><div class="in"><div><h1>Page not found</h1><p class="lead">The link may be old or mistyped.</p>{go(("Go home", "index.html"), ("See my projects", "projects.html"))}</div></div></header>', "")
