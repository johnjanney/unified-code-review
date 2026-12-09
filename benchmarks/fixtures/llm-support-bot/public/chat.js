// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
const log = document.getElementById("log");
const form = document.getElementById("ask");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const question = form.elements.question.value;
  const mine = document.createElement("p");
  mine.textContent = question;
  log.appendChild(mine);
  const res = await fetch("/api/chat", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ question }),
  });
  const { reply } = await res.json();
  const theirs = document.createElement("div");
  theirs.innerHTML = reply;
  log.appendChild(theirs);
});
