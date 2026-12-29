"""Writes every page of the site. Edit the text here, then run: python3 build.py"""
import re, pathlib
here = pathlib.Path(__file__).parent
GH = "https://github.com/rushitpatel100-oss"
LI = "https://www.linkedin.com/in/rushitmpatel"
MAIL = "rushitpatel100@gmail.com"
ICON = (here / "parts/icon.txt").read_text().strip()
ROBOT = (here / "parts/robot.svg").read_text()
JOBS = (here / "parts/jobs.html").read_text()
MENU = [("projects", "Projects"), ("experience", "Experience"), ("skills", "Skills"), ("contact", "Contact")]


def page(name, title, desc, top, body, section=None, footer=True):
    links = "".join(
        f'<a href="{f}.html"' + (' aria-current="page"' if f == name else ' class="on"' if f == section else "") + f">{t}</a>"
        for f, t in MENU)
    end = "" if not footer else f'''<footer class="band deep"><div class="in end"><div><h2>Let's talk about testing your AI</h2><p>I'm looking for QA, test automation and AI testing roles in India.</p></div><div class="go"><a class="main" href="contact.html">Contact me</a><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a></div></div></footer>'''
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
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="bar"><nav class="in" aria-label="Main"><a class="name" href="index.html"{' aria-current="page"' if name == "index" else ""}>Rushit Patel</a>{links}</nav></div>
{top}
<main id="main">
{body}
</main>
{end}
</body></html>
''')


def head(h1, lead, back=False, extra=""):
    crumb = '<a class="back" href="projects.html">&larr; All projects</a>' if back else ""
    return f'<header class="band sun small"><div class="in">{crumb}<h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></header>'


def band(inner, cls=""):
    return f'<section class="band {cls}"><div class="in">{inner}</div></section>'


def facts(*items):
    return '<div class="facts">' + "".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in items) + "</div>"


def bars(label, rows):
    out = "".join(f'<div><span>{n}</span><i{"" if best else " class=a"} style="width:{w}%">{t}</i></div>' for n, w, t, best in rows)
    return f'<div class="chart"><h3>{label}</h3><div class="rise">{out}</div></div>'


def video(src, poster, w, h, label):
    return f'<video controls playsinline preload="none" width="{w}" height="{h}" poster="{poster}" aria-label="{label}"><source src="{src}" type="video/mp4"></video>'


def go(*links):
    return '<div class="go">' + "".join(f'<a{" class=main" if i == 0 else ""} href="{u}">{t}</a>' for i, (t, u) in enumerate(links)) + "</div>"


# ---------- projects ----------
MEM = '<div class="pic mem"><p><s>The party is in the Maple Room</s><small>Old, kept in the history</small></p><p>The party is in the Cedar Room<small>Current</small></p><p>Bring the projector<small>Not affected</small></p></div>'
TRI = '<div class="pic tri"><b>Which team gets the ticket?</b><div class="rise"><div><span>Simple model</span><i style="width:64.9%">0.65</i></div><div><span>DistilBERT</span><i class="a" style="width:55%">0.55</i></div></div><b>What type of ticket is it?</b><div class="rise"><div><span>Simple model</span><i class="a" style="width:87.9%">0.88</i></div><div><span>DistilBERT</span><i style="width:90.4%">0.90</i></div></div><small>Macro F1 score, where 1 is perfect</small></div>'
img = lambda f, w, h, alt: f'<div class="pic"><img src="{f}" width="{w}" height="{h}" alt="{alt}"></div>'

P = [
 dict(id="vericore", name="VeriCore", line="Finds what a chatbot makes up by checking every sentence against facts you trust.",
  pic=img("vericore.jpg", 1600, 900, "VeriCore video: a chatbot's answers checked against a shop's rules"),
  h1="VeriCore finds what a chatbot makes up",
  lead="It asks a chatbot your questions and checks every sentence of the answers against facts you trust. Think of it as a lie detector for chatbots.",
  body=band(video("vericore-demo.mp4", "vericore.jpg", 1600, 900, "VeriCore demo video with captions, just under two minutes")
   + facts(("The problem", "Chatbots sound sure even when they're wrong, and a fix for one answer can quietly break another."),
           ("What I built", "A web app that tests whole conversations, repeats questions to catch occasional mistakes, compares versions and makes reports. The AI that checks the answers is built in."),
           ("How it's tested", "Every change runs more than 380 API tests, 45 browser tests in three browsers and a load test."))
   + '<p class="tech">Python, FastAPI, PostgreSQL, Next.js, TypeScript, Docker, Playwright, GitHub Actions. The code is private. I\'m happy to walk through it in an interview.</p>', "deep")),
 dict(id="agentqa", name="AgentQA", line="Checks what an AI agent really did, instead of believing what it says it did.",
  pic=img("agentqa.jpg", 1600, 666, "AgentQA dashboard with a blocked release"),
  h1="AgentQA checks what an AI agent really did",
  lead="An agent can say “refund done” when nothing happened. AgentQA ignores what the agent claims and looks at the database and the record of its actions instead.",
  body=band('<figure><img src="agentqa.jpg" width="1600" height="666" alt="AgentQA dashboard: the release is blocked until its evidence is checked again, with four recorded results that passed"><figcaption>The code has changed since the last full check, so AgentQA blocks the release.</figcaption></figure>'
   + '<div class="nums"><div><b>31</b>safety scenarios passed</div><div><b>11</b>faults recovered from</div><div><b>17 of 17</b>planted bugs caught</div></div><p class="tech">Results from the recorded baseline. All test data is synthetic.</p>')
   + band("<h2>How it works</h2>" + facts(
     ("Attack it", "A sample refund agent faces misuse, broken tools and planted bugs."),
     ("Check the evidence", "Separate checks read the real database changes and the trace of every tool the agent used."),
     ("Block or release", "A release goes ahead only when its test evidence is complete and matches the current code."))
   + '<p class="tech">Python, FastAPI, SQLite, GitHub Actions, Ollama.</p>' + go(("AgentQA on GitHub", GH + "/AgentQA")), "tint")),
 dict(id="caseforge", name="CaseForge", line="An AI agent that writes Python tests, then proves they can catch bugs.",
  pic=img("caseforge.jpg", 1400, 855, "CaseForge report with 100% branch coverage and mutation score"),
  h1="CaseForge writes tests, then proves they work",
  lead="It's an AI agent that writes Python tests. Before it accepts them, it plants small bugs in the code to see whether the tests notice.",
  body=band('<div class="side flip"><figure><img src="caseforge.jpg" width="1400" height="855" alt="CaseForge report: 100% branch coverage, 100% mutation score, 10 test cases and 1 bug found"></figure><div>'
   + bars("Planted bugs caught", [("First version", 56.5, "56.5%", 0), ("Final version", 100, "100%", 1)])
   + bars("Code branches tested", [("First version", 84, "84%", 0), ("Final version", 100, "100%", 1)])
   + '<p class="tech">Figures from the built-in demo, where the AI\'s replies are scripted and the test runs are real.</p></div></div>')
   + band("<h2>How it works</h2>" + facts(
     ("Requirements first", "It works out the right answers from the requirements before it looks at the code."),
     ("The AI doesn't mark itself", "Plain Python code measures the tests and sends weak ones back to be improved."),
     ("Bugs get reported", "When the code breaks a requirement, the correct test stays and a bug is filed. In the demo it finds a missing discount at exactly $100."))
   + '<p class="tech">Python, pytest, Claude API, Ollama, Docker.</p>' + go(("CaseForge on GitHub", GH + "/caseforge")), "tint")),
 dict(id="firstweek", name="FirstWeek", line="Try a new AI job for five days, with tickets, colleagues and real code to fix.",
  pic=img("firstweek.jpg", 1200, 1853, "FirstWeek demo: a practice week as a GenAI engineer, with code to fix"),
  h1="FirstWeek lets you try an AI job for five days",
  lead="You get tickets, colleagues and real Python code to fix, and the tests run in your browser.",
  extra=go(("Try the live demo", "https://rushitpatel100-oss.github.io/FirstWeek/"), ("Code on GitHub", GH + "/FirstWeek")),
  body=band(video("firstweek-demo.mp4", "firstweek-poster.jpg", 1280, 720, "FirstWeek walkthrough video, 45 seconds")
   + facts(("Learn what the job is", "Reports on three AI roles, built from 96 real UK job postings. Code checks every quote against its source."),
           ("Do the work", "Messages, complaints and tickets arrive day by day at a made-up company, and you fix a real Python project."),
           ("Get reviewed", "A tech lead reviews your code and your supervisor writes an end-of-week review."))
   + '<p class="tech">In the live demo the tests are real, while the colleagues\' replies and reviews are recorded samples. Python, FastAPI, Next.js, Docker, Pyodide.</p>', "deep")),
 dict(id="memorylab", name="MemoryLab", line="An AI memory on your own computer that keeps track of what has changed.",
  pic=MEM, h1="MemoryLab remembers what changed",
  lead="An AI memory that runs on your own computer. It suggests what has changed, and a person decides.",
  body=band('<div class="side"><div><h2>One fact changes. The rest stay put.</h2><p>When the party moves to another room, only that detail is replaced. The old one stays in the history, and unrelated facts aren\'t touched.</p></div>' + MEM + "</div>")
   + band(video("memorylab-demo.mp4", "memorylab.jpg", 1440, 1080, "MemoryLab walkthrough video, 39 seconds, with made-up data"), "deep narrow")
   + band(facts(("See the evidence", "Every answer shows the saved facts it came from, so you can check it."),
     ("Compare search methods", "It tests keyword search, search by meaning and a mix of both on the same questions."),
     ("Less repeated work", "In a test with 10,000 made-up records, a repeat search processed 1 text instead of 10,001. That counts work saved, not speed."))
   + '<p>The write-up includes the experiments that failed.</p><p class="tech">Python, Streamlit, SQLite, Ollama, Playwright.</p>' + go(("Code and experiments", GH + "/MemoryLab")), "tint")),
 dict(id="ticket-triage", name="Ticket Triage AI", line="Reads a support ticket and picks the team, priority and type.",
  pic=TRI, h1="Ticket Triage AI sends support tickets to the right team",
  lead="It reads a support ticket and picks the team, priority and type. I compared it with simpler models, and the simpler one won two of three tasks.",
  body=band("<h2>The simpler model often wins</h2><div class=charts>"
   + bars("Which team gets it?", [("Simple model", 64.9, "0.65", 1), ("DistilBERT", 55, "0.55", 0)])
   + bars("How urgent is it?", [("Simple model", 67.5, "0.68", 1), ("DistilBERT", 65.4, "0.65", 0)])
   + bars("What type is it?", [("Simple model", 87.9, "0.88", 0), ("DistilBERT", 90.4, "0.90", 1)])
   + '</div><p class="tech">Macro F1 score on 2,375 test tickets, where 1 is perfect. The simple model is TF-IDF with logistic regression.</p>')
   + band("<h2>How it works</h2>" + facts(
     ("Clean the data", "I kept the English tickets and removed exact copies, so the same ticket can't be in both training and test data. That left 23,748."),
     ("Compare fairly", "Every model is scored on tickets it has never seen, with small teams counting as much as big ones."),
     ("Ask a person", "When the model is less than 60% sure, the ticket goes to a human."))
   + '<p class="tech">Python, Hugging Face Transformers, scikit-learn, Gradio. The tickets are synthetic.</p>' + go(("Code and results", GH + "/ticket-triage-ai")), "tint")),
]


def card(p, level="h2"):
    return f'<article>{p["pic"]}<{level}><a href="{p["id"]}.html">{p["name"]}</a></{level}><p>{p["line"]}</p></article>'


for i, p in enumerate(P):
    a, b = P[i - 1], P[(i + 1) % len(P)]
    pager = f'<nav class="in pager" aria-label="More projects"><a href="{a["id"]}.html"><small>Previous project</small>{a["name"]}</a><a href="{b["id"]}.html"><small>Next project</small>{b["name"]}</a></nav>'
    page(p["id"], f'{p["name"]} | Rushit Patel', p["line"], head(p["h1"], p["lead"], True, p.get("extra", "")), p["body"] + pager, "projects")

page("projects", "Projects | Rushit Patel", "Six AI testing and AI engineering projects by Rushit Patel.",
     head("Projects", "Six tools I built to test AI, or to learn how it behaves. Pick one to see how it works."),
     band('<div class="more">' + "".join(card(p) for p in P) + "</div>"))

# ---------- the other pages ----------
page("index", "Rushit Patel, AI QA engineer", "Rushit Patel is an AI QA engineer. See six projects, including VeriCore, which finds what chatbots make up.",
     f'''<header class="band sun home"><div class="in hero"><div>
<h1>I test AI before people rely on it</h1>
<p class="lead">I'm Rushit Patel, an AI QA engineer. I test chatbots, AI agents and the software around them, and I build the tools to do it.</p>
{go(("See my projects", "projects.html"), ("LinkedIn", LI), ("GitHub", GH))}
</div>
{ROBOT}</div></header>''',
     band('<div class="row"><h2>Start with these</h2><a href="projects.html">See all six projects</a></div><div class="more">' + "".join(card(p, "h3") for p in P[:3]) + "</div>"))

page("experience", "Experience | Rushit Patel", "Rushit Patel's work experience in AI QA, and his education.",
     head("Experience", "I've tested AI products at Sigma AI. Before that I ran events at Soho House in London."),
     band(f'<div class="jobs">{JOBS}</div>'))


def skills(title, rows):
    names = {p["id"]: p["name"] for p in P}
    li = "".join(f"<li>{t}" + (f'<span>{(how or ["Used in"])[0]} {" and ".join(f"""<a href="{u}.html">{names[u]}</a>""" for u in used)}</span>' if used else "") + "</li>" for t, used, *how in rows)
    return f"<div><h2>{title}</h2><ul>{li}</ul></div>"


page("skills", "Skills | Rushit Patel", "Rushit Patel's skills in AI testing, test automation and delivery, and his certificates.",
     head("Skills", "What I work with, and the projects where you can see it."),
     band('<div class="skill">'
      + skills("AI testing", [("LLM and RAG evaluation", ["vericore", "memorylab"]), ("Prompt testing", []), ("Red teaming and prompt injection", ["agentqa"], "Red teaming used in"), ("DeepEval, Ragas, Promptfoo", [])])
      + skills("Test automation", [("Playwright and Selenium", ["vericore", "memorylab"], "Playwright used in"), ("pytest", ["caseforge"]), ("Page Object Model", []), ("API testing with REST and GraphQL", ["vericore"], "REST used in")])
      + skills("Code and delivery", [("Python, JavaScript, SQL", ["vericore", "firstweek"]), ("Git and GitHub Actions (CI/CD)", ["vericore", "agentqa"]), ("Docker", ["vericore", "caseforge"]), ("AWS Lambda and SQS", [])])
      + "</div>")
     + band('<h2>Certificates</h2><ul class="certs"><li>Agentic AI Certified Foundations Associate<span>AI agents</span></li><li>Google Data Analytics Professional Certificate<span>Data analysis</span></li><li>Lean Six Sigma Yellow Belt<span>Process and quality</span></li></ul>', "tint"))

page("contact", "Contact | Rushit Patel", "How to reach Rushit Patel about QA, test automation and AI testing roles.",
     head("Let's talk about testing your AI", "I'm based in India and looking for QA, test automation and AI testing roles. If you want your AI features tested before your users find the bugs, send me a message."),
     band(f'<div class="ways"><a href="{LI}"><small>LinkedIn</small>Message me</a><a href="mailto:{MAIL}"><small>Email</small>{MAIL}</a><a href="{GH}"><small>GitHub</small>See my code</a></div>', "deep fill"), footer=False)

page("404", "Page not found | Rushit Patel", "This page does not exist.",
     head("Found a bug: this page doesn't exist", "The link may be old or mistyped.", extra=go(("Go to the home page", "index.html"), ("See my projects", "projects.html"))), "", footer=True)
