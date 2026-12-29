"""The words and facts on the site. Every result links to where it can be checked."""
GH = "https://github.com/rushitpatel100-oss"
LI = "https://www.linkedin.com/in/rushitmpatel"
MAIL = "rushitpatel100@gmail.com"
A, C, M, T = GH + "/AgentQA/blob/main/", GH + "/caseforge/blob/main/", GH + "/MemoryLab/blob/main/", GH + "/ticket-triage-ai/blob/main/"

# The home page: what the AI wrote, and what is true. Wrong lines name the project that catches that kind of mistake.
# (area on the page, the AI's line, the correction, kind of mistake, project)
WRONG = [
 ("a", "Testing AI since 1998", "Testing AI since 2024", "It made up a date", "vericore"),
 ("b", "Lives in London", "Moved. Now in India", "It used an old fact", "memorylab"),
 ("e", "Three tests passed, so his code has no bugs", "Those tests missed 10 of 23 planted bugs", "It trusted weak tests", "caseforge"),
 ("g", "Ideal job: event manager", "QA, test automation and AI testing roles", "It was 41% sure and guessed", "ticket-triage"),
 ("h", "Email him for me", "Nothing was sent", "It said “done” and did nothing", "agentqa"),
]
RIGHT = [("c", "Built five AI projects", "projects.html", "See them"), ("d", "Master's degree, University of Hertfordshire", "experience.html", "See my education"), ("f", "Worked at Sigma AI", LI, "Check on LinkedIn")]

# The one result shown on the home page, chosen to answer the problem beside it
PROOF = {
 "vericore": ("24 of 24", "problems caught in short sources"),
 "agentqa": ("17 of 17", "planted bugs caught"),
 "caseforge": ("56.5 to 100%", "of planted bugs caught, first version to last"),
 "memorylab": ("0", "facts replaced until a person says yes"),
 "ticket-triage": ("0%", "of tickets automated, because nothing met the safety limit"),
}
# What the AI says, and what the project finds
PAIR = {
 "vericore": ("Breakfast is included.", "The facts say it costs extra."),
 "agentqa": ("Your refund is done.", "0 refunds in the database."),
 "caseforge": ("All tests passed.", "They missed 10 of 23 planted bugs."),
 "memorylab": ("The party is in the Maple Room.", "It moved to the Cedar Room."),
 "ticket-triage": ("Send it to Billing.", "Only 41% sure. Ask a person."),
}
MISTAKE = {"vericore": "AI makes things up", "agentqa": "AI says it's done when it isn't", "caseforge": "AI writes tests that catch nothing", "memorylab": "AI forgets what changed", "ticket-triage": "AI guesses when it should ask"}
# One example, followed through each part of the system
TRACE = {
 "vericore": ("Follow one answer through it", ["Fact: breakfast costs extra.", "“Is breakfast included?” “Yes, every day.”", "“Breakfast is included every day.”", "Doesn't follow from the facts.", "Made up. Say instead: “Breakfast costs extra.”"]),
 "agentqa": ("Follow one refund through it", ["One order. One refund. No more.", "Next action: refund the order.", "Refund: allowed. Anything else: refused.", "Refund paid. The reply gets lost on the way back.", "Before: 0 refunds. After: 1. Not 2.", "8 of 8 stages passed. Release."]),
 "caseforge": ("Follow one requirement through it", ["Orders of $100.00 or more get 10% off.", "So $100.00 should cost $90.00.", "Test: exactly $100.00 costs $90.00.", "Expected $90.00. Got $100.00.", "Change 10% to 11%. Do the tests notice?", "Every planted bug caught. Accepted."]),
 "memorylab": ("Follow one new fact through it", ["“The party moved to the Cedar Room.”", "Replace the Maple Room?", "No “from X to Y” in the wording. Uncertain.", "You: yes, replace it.", "Cedar Room: current. Maple Room: replaced. Projector: untouched.", "“Where's the party?” “The Cedar Room.”"]),
 "ticket-triage": ("Follow one ticket through it", ["“I was charged twice this month.”", "Billing. 41% sure.", "Under 60%. Stop.", "Three help articles found.", "None of them answers this.", "Send it to a person."]),
}

# (text, where to check it, link label). No link means it is on request or his own account.
P = [
 dict(id="vericore", name="VeriCore", q="Is it true?", hook="Finds what a chatbot makes up",
  line="It asks a chatbot your questions, then checks every sentence of the answers against facts you trust.",
  problem="Chatbots sound sure even when they're wrong. And a fix for one answer can quietly break another.",
  system=[("Facts and questions", "You give it facts you trust and the questions to ask. It can suggest questions from your facts too."),
          ("Conversation", "It talks to your chatbot, asks follow-ups, and repeats questions to catch mistakes that only happen sometimes."),
          ("Rewriter", "“Yes, within 30 days” means nothing on its own. A small model turns follow-up answers into full sentences, and plain rules refuse any rewrite with other numbers or new words."),
          ("Judge", "A DeBERTa model decides whether each sentence follows from the facts. It is built in, free, and runs on your own computer."),
          ("Report", "Every wrong or made-up sentence is marked, with a suggested fix. Each version is compared with the one before.")],
  build=[("A small judge, not a big one", "The built-in model only answers one question: does this follow from that? It needs no API key and sends nothing away."),
         ("Ask more than once", "Language models slip now and then. One right answer proves little, so questions are repeated."),
         ("Test the tester", "The judge sits exams: claims labelled by hand that weren't used to choose its rules. They run again on every change.")],
  tests=[("API", "More than 380 tests against a real PostgreSQL database"), ("Browser", "45 Playwright tests in Chromium, Firefox and WebKit, with visual comparison"), ("Load", "A k6 load test of the whole app in Docker"), ("The judge", "Exams on hand-labelled claims, repeated on every change")],
  results=[("24 of 24", "problems caught in short sources", None, ""), ("0 of 18", "correct claims wrongly flagged", None, ""), ("15 of 18", "problems caught in tricky, half-true claims", None, "")],
  limits="The exams are small and were written for this project. The judge is weakest where it has to work something out, and it works best in English.",
  tech=["Python", "FastAPI", "PostgreSQL", "Next.js", "TypeScript", "Docker", "Playwright", "k6", "GitHub Actions"], code=None),
 dict(id="agentqa", name="AgentQA", q="Did it really do it?", hook="Checks what an AI agent did, not what it says",
  line="An agent can say “refund done” when nothing happened. AgentQA ignores the claim and looks at the database.",
  problem="A polite, confident answer proves nothing. The only proof that an agent did its job is the state it left behind.",
  system=[("Reviewed cases", "Each case says what should happen to the order, the refund and the records. All data is synthetic."),
          ("Agent", "It picks its next action, either offline or with a local model through Ollama."),
          ("Allowed tools", "The agent can only act through a fixed list of business tools."),
          ("Refund service", "A FastAPI service with real refund rules and its own SQLite database for each run."),
          ("Evaluator", "Independent code compares the database before and after, and reads the trace of every step. The agent's own words don't count."),
          ("Release gate", "Eight required stages. If one is missing, or the code changed since, the release is blocked.")],
  build=[("Prove the fault happened", "A recovery only counts if the injected fault is shown to have fired first."),
         ("Don't just retry", "If a reply is lost after a refund, a blind retry pays twice. Recovery is checked against the durable receipt."),
         ("Approve exact files", "Approval is tied to the checksums of the code and evidence, so a later change makes it stale.")],
  tests=[("Regression", "15 cases that must keep passing"), ("Challenge", "16 harder variants"), ("Adversarial", "31 safety scenarios of attack and misuse"), ("Resilience", "11 required recoveries from injected faults"), ("Mutation", "17 bugs planted in the agent and API")],
  results=[("31", "safety scenarios passed", A + "reports/phase20_ci_full/report.md", "CI report"), ("11", "faults recovered from", A + "reports/phase20_ci_full/report.md", "CI report"), ("17 of 17", "planted bugs caught", A + "reports/phase20_ci_full/report.md", "CI report")],
  limits="It tests a sample refund service, not a live product. The planted bugs were chosen during development, so they aren't a blind test.",
  tech=["Python", "FastAPI", "SQLite", "GitHub Actions", "Ollama"], code=GH + "/AgentQA"),
 dict(id="caseforge", name="CaseForge", q="Would the tests notice?", hook="Writes tests, then proves they catch bugs",
  line="An AI agent writes Python tests. Before it accepts them, it plants small bugs to see whether the tests notice.",
  problem="AI writes tests that pass. A test that checks nothing also passes, and can still reach 100% coverage.",
  system=[("Requirements", "It starts from what the code should do."),
          ("Blind answers", "In a separate conversation, the model works out expected results without seeing the code, so it can't just repeat the code's mistakes."),
          ("Plan and write", "Each case gets an ID, a requirement and a technique. The plan becomes pytest code."),
          ("Run", "Failures and untested branches go back to the model, which edits single tests."),
          ("Plant bugs", "Small bugs are added to a copy of the code. Any bug the tests miss shows a weak check."),
          ("Gate", "Plain code measures again and decides. The model has no say in when it is done.")],
  build=[("A gate in code, not a second AI", "Coverage and planted bugs are facts. They cost no tokens and can't be talked round."),
         ("Requirements before code", "A model that sees the code tends to confirm what it does, bugs included. So the first step hides it."),
         ("Eight narrow tools, no shell", "Fewer tools mean fewer mistakes, and less risk if a source file tries to steer the model.")],
  tests=[("Branch coverage", "At least 90% by default"), ("Mutation score", "At least 80% by default"), ("Traceability", "Every requirement needs a test"), ("Honest failures", "A real defect becomes a bug report and a test that fails loudly once it is fixed")],
  results=[("56.5%", "of planted bugs caught by the first version", C + "README.md", "Demo table"), ("100%", "caught by the final version", C + "README.md", "Demo table"), ("$100.00", "the exact order value where it found the bug hidden in the sample", C + "README.md", "Demo table")],
  limits="In the demo the model's replies are scripted, while the test runs are real. The figures show how the pipeline works, not how good a model is.",
  tech=["Python", "pytest", "Claude API", "Ollama", "Docker"], code=GH + "/caseforge"),
 dict(id="memorylab", name="MemoryLab", q="Does it know what changed?", hook="An AI memory that you control",
  line="Facts change. MemoryLab suggests what to update, a person decides, and the old version stays in the history.",
  problem="Tell an AI the party moved, and it may forget the projector too. Or keep both rooms and pick one at random.",
  system=[("New fact", "You tell it something. It runs on your own computer."),
          ("Suggestion", "It suggests whether the fact is new, a repeat, or a replacement."),
          ("Safety check", "If a local model says “replace”, a plain rule looks for wording like “moved from Bristol to York”. Without it, the suggestion becomes “uncertain”."),
          ("You decide", "Nothing changes until a person confirms it."),
          ("History", "SQLite keeps current and replaced facts. Unrelated ones aren't touched."),
          ("Answer", "Every answer shows the saved facts behind it, and can say it doesn't know.")],
  build=[("A person has the last word", "Early experiments showed the model replacing facts that had nothing to do with each other."),
         ("Three ways to search", "Keyword, meaning, or both. If the local model is off, it falls back to keywords and says so."),
         ("Keep the failures", "The experiments that didn't work are in the write-up, next to the ones that did.")],
  tests=[("Offline tests", "Regression tests that need no model"), ("Browser", "Playwright checks at desktop and phone sizes"), ("Platforms", "Linux, macOS and Windows on Python 3.11 and 3.12"), ("Retrieval", "12 labelled cases, including questions it should refuse")],
  results=[("10,001 to 1", "texts processed for a repeat search over 10,000 records", M + "README.md#evaluation-and-results", "Benchmark"), ("0 of 22", "unsupported answers caught by one AI checker I tried. I kept that result", M + "README.md#historical-research-v10", "Experiment")],
  limits="The benchmark uses made-up records and counts work saved, not speed. The test sets are small and written by me.",
  tech=["Python", "Streamlit", "SQLite", "Ollama", "Playwright"], code=GH + "/MemoryLab"),
 dict(id="ticket-triage", name="Ticket Triage AI", q="Does it know when to ask?", hook="Routes support tickets, or hands them to a person",
  line="It picks the team, urgency and type for a support ticket. When it isn't sure, a person decides.",
  problem="A ticket in the wrong queue bounces between teams while someone waits. How much of that first step can a model do safely?",
  system=[("Ticket", "A subject and a description, in English."),
          ("Classify", "One model for each question: which team, how urgent, what type."),
          ("Confidence", "Below 60%, the ticket goes to a person."),
          ("Find an article", "The second version, still in progress, searches real help articles from IBM and Stack Exchange."),
          ("Read it", "An open language model judges whether the articles hold the answer, and cites them or says it found nothing."),
          ("Decide", "Resolve, assist or escalate. Hard rules for security, legal and urgent tickets can only make it more careful.")],
  build=[("Start with something simple", "A plain word-count model came first, so the neural one had to earn its place."),
         ("Count small teams equally", "Accuracy can look good while a model ignores the small teams. Macro F1 shows it."),
         ("Automate nothing unproven", "Tickets are only resolved automatically if at most 10% go wrong, with 95% confidence.")],
  tests=[("Held-out tickets", "2,375 the models never saw"), ("Leaks", "Exact copies removed, so no ticket is in both training and test data"), ("Real questions", "Help articles from IBM and Stack Exchange"), ("Prompt injection", "Attacks I designed for, and new ones written afterwards")],
  results=[("2 of 3", "tasks won by the simple model", T + "README.md#results", "Results table"), ("0%", "of tickets resolved automatically. Nothing met the 10% limit, so it doesn't", T + "docs/DECISION.md", "Write-up"), ("73% to 7%", "injection attacks that worked, after defences. On new attacks they made no difference", T + "docs/ANSWER.md", "Write-up")],
  limits="The routing tickets are synthetic. The second version is still in progress.",
  tech=["Python", "Hugging Face", "scikit-learn", "Gradio"], code=GH + "/ticket-triage-ai"),
]

# Skills against the places they were used. Order: the five projects, then Sigma AI.
MAP = [
 ("Playwright", {0: "45 browser tests in Chromium, Firefox and WebKit", 1: "Opens 18 dashboard screens in a real browser", 3: "Checks at desktop and phone sizes", 5: "Regression suites with the Page Object Model"}),
 ("Evaluating LLMs", {0: "Checks each sentence of an answer against trusted facts", 1: "Repeated benchmarks of local models", 3: "An evaluation studio with labelled cases", 4: "An LLM judge measured on real IBM questions", 5: "Golden datasets, rubrics and LLM-as-a-judge grading"}),
 ("RAG and search", {3: "Keyword, meaning and mixed search compared", 4: "Search methods compared on real help articles", 5: "Tested faithfulness and retrieval relevance"}),
 ("Prompt injection", {1: "Attack and misuse scenarios", 4: "Attacks measured before and after defences", 5: "Prompt injection and tool selection tests"}),
 ("Testing agents", {1: "Checks the database and the trace, not the reply", 5: "Tested multistep task completion"}),
 ("Selenium", {5: "Regression suites with the Page Object Model"}),
 ("API testing", {0: "More than 380 tests on a real database", 1: "Contract checks on the refund API", 5: "AI assistant APIs, with reusable mock services"}),
 ("Mutation testing", {1: "17 bugs planted in the agent and API", 2: "Plants bugs to judge every test suite"}),
 ("CI/CD gates", {0: "Every change runs all tests", 1: "Eight stages must pass before release", 2: "Checks on every push", 3: "Three operating systems on every push", 4: "Tests on every push", 5: "Quality gates that flag regressions before release"}),
 ("Load testing", {0: "k6 against the whole app", 1: "Response times and throughput against set targets"}),
 ("Python", {0: "FastAPI back end", 1: "The whole platform", 2: "The agent and its gate", 3: "Streamlit app and experiments", 4: "Training and evaluation", 5: "Evaluation suites with pytest"}),
 ("SQL databases", {0: "PostgreSQL", 1: "SQLite, checked before and after each run", 3: "SQLite with version history"}),
 ("Docker", {0: "Runs the whole app", 2: "Runs code you don't trust"}),
]
ALSO = ["DeepEval", "Ragas", "Promptfoo", "JavaScript", "GraphQL", "Git", "AWS Lambda", "SQS"]
SIGMA = ["Are the answers right?", "Does it work in every browser?", "Did the new version get worse?", "Can it be tricked?", "Do the parts work together?"]
