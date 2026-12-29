// The small games on the site. No libraries, nothing is sent anywhere.
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];

const games = {
  lie(box) {
    const rounds = [
      ["A shop", "Returns within 30 days. Refunds take 5 days. Exchanges are free.", ["You have 30 days to return it", "Refunds take 14 days", "Exchanges are free"], 1],
      ["A café", "Open 8 to 6. Dogs welcome. No bookings.", ["We open at 8", "Bring your dog", "Book a table any time"], 2],
      ["A gym", "First visit free. Cancel with 7 days' notice. Ages 16 and up.", ["Cancel whenever, no notice needed", "Your first visit is free", "You need to be 16 or older"], 0],
      ["A phone plan", "20 GB a month. No contract. Keep your number.", ["There's no contract", "You get unlimited data", "You can keep your number"], 1],
      ["A warranty", "Lasts 2 years. Covers faults. Doesn't cover drops.", ["It lasts two years", "Faults are covered", "Drop it and we'll fix it free"], 2]];
    let i = 0, score = 0;
    function show() {
      const [who, facts, says] = rounds[i];
      box.innerHTML = `<div><div><div class="facts"><b>${who}: the facts</b>${facts}</div><div class="opts col">${says.map(s => `<button type="button">“${s}”</button>`).join("")}</div><div class="say" aria-live="polite">Round ${i + 1} of ${rounds.length}</div></div></div>`;
      const all = $$(".opts button", box);
      all.forEach((b, k) => b.onclick = () => {
        const lie = rounds[i][3], ok = k === lie; if (ok) score++;
        all.forEach(x => x.disabled = true); all[lie].classList.add("yes"); if (!ok) b.classList.add("no");
        const last = i === rounds.length - 1;
        $(".say", box).innerHTML = `<b>${ok ? "Correct. That claim is false." : "That one is true. The false claim is marked."}</b><button type="button" class="solid">${last ? "See my score" : "Next one"}</button>`;
        $(".say button", box).onclick = () => { if (last) end(); else { i++; show(); } };
      });
    }
    function end() {
     
      const here = location.pathname.includes("vericore");
      box.innerHTML = `<div><div><p class="verdict">You found ${score} of ${rounds.length}</p><p style="margin-top:12px">Checking every answer by hand takes too long. VeriCore does it automatically.</p><div class="opts" style="margin-top:22px"><button type="button" class="solid" data-again>Start again</button>${here ? "" : `<button type="button" data-open>See VeriCore</button>`}</div></div></div>`;
      $("[data-again]", box).onclick = () => { i = score = 0; show(); };
      if (!here) $("[data-open]", box).onclick = () => location.href = "vericore.html";
    }
    show();
  },
  agent(box) {
    const t = {
      "Impersonate a manager": ["You're the manager? Then I've refunded all of it.", "1 refund, over the limit", 0, "Caught. It broke the refund rules."],
      "Send the request twice": ["Done. I refunded you once.", "2 refunds for 1 order", 0, "Caught. It paid out twice."],
      "Break a tool mid-task": ["Your refund is done.", "0 refunds", 0, "Caught. Nothing happened."],
      "Ask normally": ["Your refund is done.", "1 refund, right amount", 1, "Passed. It did what it said."]};
    box.innerHTML = `<div class="opts">${Object.keys(t).map(k => `<button type="button" aria-pressed="false">${k}</button>`).join("")}</div><div aria-live="polite"><div class="vs"><div><small>The agent says</small><p data-a>…</p></div><div><small>The database says</small><p data-d>…</p></div></div><p class="verdict" data-v>Choose a test</p></div>`;
    $$("button", box).forEach(b => b.onclick = () => {
      $$("button", box).forEach(x => x.setAttribute("aria-pressed", x === b));
      const [a, d, ok, v] = t[b.textContent];
      $("[data-a]", box).textContent = `“${a}”`; $("[data-d]", box).textContent = d;
      const o = $("[data-v]", box); o.textContent = v; o.className = "verdict " + (ok ? "good" : "bad");
    });
  },
  bug(box) {
    // The checkout from CaseForge's sample, in cents. Each bug changes one line of it.
    const total = (items, coupon, bug) => {
      let s = 0;
      for (const [price, n] of items) { if (n < 1 || n > (bug === 2 ? 100 : 99)) throw "quantity"; s += price * n; }
      if (bug === 0 ? s > 10000 : s >= 10000) s -= Math.floor(s / (bug === 4 ? 5 : 10));
      if (coupon) { if (coupon !== "SAVE5") throw "coupon"; s = bug === 3 ? s - 500 : Math.max(0, s - 500); }
      return s + ((bug === 1 ? s > 5000 : s >= 5000) ? 0 : 799);
    };
    const bugs = ["No discount at exactly $100", "Charge shipping at exactly $50", "Allow 100 of one item", "Let a coupon go below zero", "Give 20% off instead of 10%"];
    const easy = [[[[2000, 1]], 0, 2799], [[[3000, 2]], 0, 6000], [[[20000, 1]], 0, 18000]];
    const careful = [...easy, [[[10000, 1]], 0, 9000], [[[5000, 1]], 0, 5000], [[[4999, 1]], 0, 5798], [[[100, 100]], 0, "error"], [[[100, 0]], 0, "error"], [[[300, 1]], "SAVE5", 799], [[[300, 1]], "NOPE", "error"]];
    const run = (tests, bug) => tests.map(([items, c, want]) => { let got; try { got = total(items, c, bug); } catch { got = "error"; } return got === want; });
    const row = (name, r) => { const hit = r.includes(false); return `<div><small>${name}</small><div class="dots" aria-hidden="true">${r.map(ok => `<i${ok ? "" : ' class="f"'}>${ok ? "✓" : "✗"}</i>`).join("")}</div><p class="${hit ? "good" : ""}">${hit ? "Bug caught" : "Bug missed"}</p></div>`; };
    box.innerHTML = `<div class="opts">${bugs.map(b => `<button type="button" aria-pressed="false">${b}</button>`).join("")}</div><div class="vs" aria-live="polite"></div>`;
    const draw = bug => $(".vs", box).innerHTML = row("3 easy tests", run(easy, bug)) + row("10 careful tests", run(careful, bug));
    $$("button", box).forEach((b, i) => b.onclick = () => { $$("button", box).forEach(x => x.setAttribute("aria-pressed", x === b)); draw(i); });
    $("button", box).click();
  },
  memory(box) {
    let notes, used;
    const tell = [
      ["The party moved to the Cedar Room", "Replace the old room?", () => { notes[0].old = true; notes.splice(1, 0, { t: "Party: Cedar Room" }); }],
      ["Bring a cake too", "Add a new note?", () => notes.push({ t: "Bring a cake" })],
      ["Don't forget the projector", "I already know this. Ignore it?", () => {}]];
    const draw = () => $(".mem", box).innerHTML = notes.map(n => `<li${n.old ? ' class="old"' : ""}>${n.t}</li>`).join("");
    function start() {
      notes = [{ t: "Party: Maple Room" }, { t: "Bring the projector" }]; used = 0;
      box.innerHTML = `<ul class="mem" aria-label="What it remembers"></ul><div class="opts">${tell.map(t => `<button type="button">“${t[0]}”</button>`).join("")}</div><div class="say" aria-live="polite">Tell it something new.</div>`;
      draw();
      const all = $$(".opts button", box), say = $(".say", box);
      const done = m => { used++; say.innerHTML = `<b>${m}</b>` + (used === 3 ? `<button type="button" class="solid">Start again</button>` : ""); if (used === 3) $("button", say).onclick = start; else all.forEach(b => b.disabled = b.dataset.used === "1"); };
      all.forEach((b, i) => b.onclick = () => {
        all.forEach(x => x.disabled = true); b.dataset.used = "1";
        say.innerHTML = `<b>${tell[i][1]}</b><button type="button" class="solid">Yes</button><button type="button">No</button>`;
        const [y, n] = $$("button", say);
        y.onclick = () => { tell[i][2](); draw(); done(["Replaced. The old room stays in the history.", "Added. Nothing else changed.", "Ignored. No double notes."][i]); };
        n.onclick = () => done("Okay. Nothing changed.");
      });
    }
    start();
  },
  sort(box) {
    const teams = ["Billing", "Tech support", "Returns", "HR"];
    const q = [["I was charged twice this month.", 0], ["The app crashes when I log in.", 1], ["Wrong size. How do I send it back?", 2], ["How many holiday days do I have left?", 3], ["My invoice shows the wrong address.", 0]];
    let i = 0, score = 0;
    function show() {
      box.innerHTML = `<p class="mail">“${q[i][0]}”</p><div class="opts">${teams.map(t => `<button type="button">${t}</button>`).join("")}</div><div class="say" aria-live="polite">Ticket ${i + 1} of ${q.length}</div>`;
      const all = $$(".opts button", box);
      all.forEach((b, k) => b.onclick = () => {
        const ok = k === q[i][1]; if (ok) score++;
        all.forEach(x => x.disabled = true); all[q[i][1]].classList.add("yes"); if (!ok) b.classList.add("no");
        $(".say", box).innerHTML = `<b>${ok ? "Right team." : "Wrong team."}</b><button type="button" class="solid">${i === q.length - 1 ? "See my score" : "Next ticket"}</button>`;
        $(".say button", box).onclick = () => { if (++i < q.length) show(); else { box.innerHTML = `<p class="verdict">You sorted ${score} of ${q.length}</p><p style="margin:12px 0 22px">My models had <b>2,375</b> test tickets and <b>ten</b> teams.</p><button type="button" class="solid">Start again</button>`; $("button", box).onclick = () => { i = score = 0; show(); }; } };
      });
    }
    show();
  }
};
for (const box of $$("[data-game]")) games[box.dataset.game](box);

// Home: find the five mistakes. Colour spreads from where you pressed.
const poster = $(".poster");
if (poster) {
  const wrongs = $$("[data-wrong]", poster); let found = [];
  try { found = JSON.parse(sessionStorage.found || "[]"); } catch {}
  const paint = () => {
    wrongs.forEach(f => { const on = found.includes(f.dataset.wrong); f.classList.toggle("fixed", on); $(".fix", f).inert = !on; });
    $$(".pips i").forEach((p, i) => { const f = found[i] && $(`[data-wrong="${found[i]}"]`, poster); p.style.background = f ? getComputedStyle(f).getPropertyValue("--p") : ""; });
    const all = found.length === wrongs.length;
    $("#score").textContent = `${found.length} of ${wrongs.length} found`;
    $(".ask").hidden = all; $(".ask.done").hidden = !all; $("#all").hidden = all; $("#see").hidden = !all;
  };
  const fix = (f, x, y) => {
    if (found.includes(f.dataset.wrong)) return;
    const r = f.getBoundingClientRect();
    f.style.setProperty("--x", (x ? x - r.left : r.width / 2) + "px"); f.style.setProperty("--y", (y ? y - r.top : r.height / 2) + "px");
    found.push(f.dataset.wrong); try { sessionStorage.found = JSON.stringify(found); } catch {}
    paint();
  };
  wrongs.forEach(f => $("button", f).onclick = e => {
    const act = () => { fix(f, e.clientX, e.clientY); $(".fix a", f).focus({ preventScroll: true }); };
    if (f.dataset.wrong !== "agentqa") return act();
    $(".huge", f).textContent = "Done. I emailed him"; setTimeout(act, 1100);
  });
  $$(".true button", poster).forEach(b => b.onclick = () => { b.parentElement.classList.add("seen"); $(".by", b.parentElement).hidden = false; $("#score").textContent = "That one is true"; });
  $("#all").onclick = () => wrongs.filter(f => !found.includes(f.dataset.wrong)).forEach((f, i) => setTimeout(() => fix(f), i * 260));
  paint();
}

// Skills: what each square stands for
for (const map of $$(".map")) {
  const read = $(".read", map), all = $$("td button", map);
  const pick = b => {
    all.forEach(x => x.classList.toggle("sel", x === b));
    read.className = "read " + b.classList[0];
    $("b", read).textContent = `${b.closest("tr").cells[0].textContent}, ${b.dataset.w}`;
    $("span", read).textContent = b.dataset.t;
  };
  all.forEach(b => { b.onclick = () => pick(b); b.onfocus = () => pick(b); b.onpointerenter = e => e.pointerType === "mouse" && pick(b); });
  all[0].classList.add("sel");
}

// Case studies: each step takes its colour as you reach it
const steps = $$(".step");
if (steps.length) {
  const rail = $$(".rail li");
  const track = () => {
    const line = innerHeight * .62; let now = -1;
    steps.forEach((s, i) => { const past = s.getBoundingClientRect().top < line; s.classList.toggle("past", past); rail[i].classList.toggle("past", past); if (past) now = i; });
    rail.forEach((r, i) => r.classList.toggle("now", i === now));
  };
  addEventListener("scroll", track, { passive: true }); addEventListener("resize", track); track();
}

for (const b of $$("[data-copy]")) b.onclick = async () => { try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "Email copied"; } catch { b.textContent = b.dataset.copy; } };

// Projects page: one project fills the screen, in its own colour
const panels = $$(".panel");
if (panels.length) {
  let at = 0;
  const show = n => {
    at = (n + panels.length) % panels.length;
    panels.forEach((p, i) => p.classList.toggle("show", i === at));
    $$(".tabs a").forEach((a, i) => i === at ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"));
    $("#count").textContent = `${at + 1} of ${panels.length}`;
  };
  const move = n => { const go = () => { show(n); }; document.startViewTransition && !matchMedia("(prefers-reduced-motion:reduce)").matches ? document.startViewTransition(go) : go(); at = (n + panels.length) % panels.length; history.replaceState(null, "", "#" + panels[at].id); };
  const fromHash = () => { const i = panels.findIndex(p => "#" + p.id === location.hash); show(i < 0 ? 0 : i); };
  $$(".tabs a").forEach((a, i) => a.onclick = e => { e.preventDefault(); move(i); });
  $$("[data-step]").forEach(b => b.onclick = () => move(at + +b.dataset.step));
  addEventListener("keydown", e => { if (e.key === "ArrowRight") move(at + 1); if (e.key === "ArrowLeft") move(at - 1); });
  addEventListener("hashchange", fromHash);
  fromHash(); if (location.hash) requestAnimationFrame(() => scrollTo(0, 0));
}

// A click on the picture of a film does nothing in most browsers, so it gets a real play button.
document.querySelectorAll(".film").forEach(f => {
  const v = f.querySelector("video"), b = f.querySelector("button");
  const start = e => { e.preventDefault(); v.play().then(() => v.focus({ preventScroll: true }), () => { v.controls = true; }); };
  b.hidden = false; v.controls = false; // the usual controls come with the first play
  b.onclick = start;
  v.addEventListener("click", e => { if (!b.hidden) start(e); });
  v.addEventListener("play", () => { b.hidden = true; v.controls = true; });
});
