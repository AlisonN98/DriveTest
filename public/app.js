(function () {
  "use strict";

  /** @type {typeof window.QUESTIONS} */
  let bank = [];
  let session = [];
  let index = 0;
  let score = 0;
  let answered = false;

  const el = {
    welcome: document.getElementById("screen-welcome"),
    quiz: document.getElementById("screen-quiz"),
    results: document.getElementById("screen-results"),
    start: document.getElementById("btn-start"),
    again: document.getElementById("btn-again"),
    next: document.getElementById("btn-next"),
    progress: document.getElementById("progress-bar"),
    qNum: document.getElementById("q-num"),
    qEn: document.getElementById("q-en"),
    qPt: document.getElementById("q-pt"),
    options: document.getElementById("options"),
    feedback: document.getElementById("feedback"),
    feedbackText: document.getElementById("feedback-text"),
    scoreVal: document.getElementById("score-val"),
    scoreTotal: document.getElementById("score-total"),
  };

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function prepareSession() {
    bank = window.QUESTIONS || [];
    if (!bank.length) {
      alert("Nenhuma pergunta carregada. Verifique questions.js.");
      return;
    }
    session = shuffle(bank).map((raw) => {
      const opts = raw.options.map((o, i) => ({ ...o, orig: i }));
      const shuffled = shuffle(opts);
      const correct = shuffled.findIndex((o) => o.orig === raw.correct);
      return {
        en: raw.en,
        pt: raw.pt,
        options: shuffled.map((o) => ({ en: o.en, pt: o.pt })),
        correct,
        explain: raw.explain,
      };
    });
    index = 0;
    score = 0;
    answered = false;
  }

  function showScreen(which) {
    el.welcome.classList.toggle("hidden", which !== "welcome");
    el.quiz.classList.toggle("hidden", which !== "quiz");
    el.results.classList.toggle("hidden", which !== "results");
  }

  function updateProgress() {
    const pct = session.length ? ((index + (answered ? 1 : 0)) / session.length) * 100 : 0;
    el.progress.style.width = Math.min(100, pct) + "%";
    el.qNum.textContent = "Question " + (index + 1) + " of " + session.length;
  }

  function renderQuestion() {
    answered = false;
    const q = session[index];
    el.qEn.textContent = q.en;
    el.qPt.textContent = q.pt;
    el.options.innerHTML = "";
    el.feedback.classList.remove("visible", "ok", "bad");
    el.feedbackText.textContent = "";
    el.next.classList.add("hidden");

    q.options.forEach((opt, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "option-btn";
      b.innerHTML =
        '<span class="opt-en"></span><span class="opt-pt"></span>';
      b.querySelector(".opt-en").textContent = opt.en;
      b.querySelector(".opt-pt").textContent = opt.pt;
      b.addEventListener("click", () => onPick(i, b));
      el.options.appendChild(b);
    });

    updateProgress();
  }

  function onPick(picked, btn) {
    if (answered) return;
    answered = true;
    const q = session[index];
    const buttons = el.options.querySelectorAll(".option-btn");
    buttons.forEach((b, i) => {
      b.disabled = true;
      if (i === q.correct) b.classList.add("correct");
      else if (i === picked) b.classList.add("wrong");
    });

    const ok = picked === q.correct;
    if (ok) score++;

    el.feedback.classList.add("visible", ok ? "ok" : "bad");
    el.feedbackText.innerHTML =
      "<strong>" +
      (ok ? "Correct" : "Incorrect") +
      "</strong>" +
      " — " +
      q.explain.en +
      "<br><span style=\"color:#5c5c5c;font-size:0.9em;margin-top:0.35rem;display:block\">" +
      q.explain.pt +
      "</span>";

    el.next.classList.remove("hidden");
    updateProgress();
  }

  function finish() {
    el.scoreVal.textContent = String(score);
    el.scoreTotal.textContent = String(session.length);
    showScreen("results");
    el.progress.style.width = "100%";
  }

  el.start.addEventListener("click", () => {
    prepareSession();
    if (!session.length) return;
    showScreen("quiz");
    renderQuestion();
  });

  el.next.addEventListener("click", () => {
    index++;
    if (index >= session.length) finish();
    else renderQuestion();
  });

  el.again.addEventListener("click", () => {
    prepareSession();
    if (!session.length) return;
    showScreen("quiz");
    renderQuestion();
  });
})();
