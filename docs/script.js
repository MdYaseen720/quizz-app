let questions = [];
let index = 0;
let score = 0;
let locked = false;
const $ = id => document.getElementById(id);
fetch("data.json")
  .then(res => res.json())
  .then(d => {
    questions = d.questions;
    showBest();
    if (questions.length === 0) {
      $("best").textContent = "No questions yet. Add some in the Python program, then export.";
      $("go").disabled = true;
    }
  })
  .catch(() => {
    $("best").textContent =
      "Could not load data.json. Run the export option in the Python program and open this page with Live Server.";
    $("go").disabled = true;
  });
function showBest() {
  $("best").textContent =
    "Questions: " + questions.length + "   |   Best score: " + (localStorage.getItem("best") || 0);
}
// Fisher-Yates shuffle: every order is equally likely
function shuffle(list) {
  const a = list.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
function showQuestion() {
  locked = false;
  const q = questions[index];
  $("question").textContent = q.question;
  $("count").textContent = "Question " + (index + 1) + " of " + questions.length;
  $("progress").style.width = (index / questions.length * 100) + "%";
  $("score").textContent = "Score: " + score;
  $("explain").textContent = "";
  const box = $("answers");
  box.innerHTML = "";
  shuffle([q.correct, q.wrong1, q.wrong2, q.wrong3]).forEach(text => {
    const b = document.createElement("button");
    b.textContent = text;
    b.onclick = () => check(b, text);
    box.appendChild(b);
  });
}
function check(button, answer) {
  if (locked) return;
  locked = true;
  const right = questions[index].correct;
  if (answer === right) {
    score = score + 1;
    button.classList.add("right");
  } else {
    button.classList.add("wrong");
    document.querySelectorAll("#answers button").forEach(b => {
      if (b.textContent === right) b.classList.add("right");
    });
  }
  const why = questions[index].explanation;
  $("explain").textContent = why ? "Why: " + why : "";
  setTimeout(() => {
    index = index + 1;
    if (index < questions.length) showQuestion();
    else finish();
  }, why ? 3000 : 900);
}
function finish() {
  $("game").hidden = true;
  $("result").hidden = false;
  $("progress").style.width = "100%";
  $("final").textContent = "You scored " + score + " out of " + questions.length;
  const best = Number(localStorage.getItem("best")) || 0;
  if (score > best) {
    localStorage.setItem("best", score);
    $("newbest").textContent = "New best score!";
  } else {
    $("newbest").textContent = "Best score: " + best;
  }
}
$("go").onclick = () => {
  index = 0;
  score = 0;
  $("start").hidden = true;
  $("result").hidden = true;
  $("game").hidden = false;
  showQuestion();
};
$("again").onclick = () => {
  $("result").hidden = true;
  $("start").hidden = false;
  showBest();
};