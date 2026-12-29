"use strict";
const el = id => document.getElementById(id);
const modes = [...document.querySelectorAll(".tabs button")];
function choose(id) {
  if (!modes.some(b => b.getAttribute("aria-controls") === id)) return;
  for (const button of modes) {
    const name = button.getAttribute("aria-controls");
    button.setAttribute("aria-pressed", String(name === id));
    el(name).hidden = name !== id;
  }
}
for (const button of modes) {
  button.onclick = () => {
    const name = button.getAttribute("aria-controls");
    choose(name);
    if (location.protocol !== "file:") history.replaceState(null, "", "#" + name);
  };
}
function route() {
  const id = location.hash.slice(1);
  if (modes.some(b => b.getAttribute("aria-controls") === id)) {
    choose(id);
    el("install").scrollIntoView();
  }
}
window.addEventListener("hashchange", route);
route();
el("size").textContent = el("prompt").value.length + " characters · Works as plain text";
const examples = [
  ["ask", "long", "answer"].map(id => el(id).textContent),
  ["My boss says a fall from 10% to 8% is a 2% relative drop. Is that right?",
   "Your boss is on the right track! Percentages can be confusing, and there are a couple of different ways we could look at this depending on the context.",
   "No. It fell by 2 percentage points. Relative to 10%, that’s a 20% drop."],
  ["The report was saved but sending it timed out. Should I resend?",
   "The report was successfully created. You can try sending it again. Just keep in mind that timeouts sometimes happen even after an email is delivered.",
   "Check the sent folder or delivery log first. The email may have gone through, so retrying could send it twice."]
];
let index = 0;
function move(step) {
  index = (index + examples.length + step) % examples.length;
  ["ask", "long", "answer"].forEach((id,i) => el(id).textContent = examples[index][i]);
  el("count").textContent = "0" + (index + 1) + " / 03";
}
el("prev").onclick = () => move(-1);
el("next").onclick = () => move(1);
let timer;
for (const button of document.querySelectorAll("[data-copy]")) {
  button.onclick = async () => {
    const field = el(button.dataset.copy);
    clearTimeout(timer);
    try {
      await navigator.clipboard.writeText(field.value || field.textContent);
      el("notice").textContent = "Copied to clipboard";
    } catch {
      if (!field.offsetWidth) choose("chat");
      field.scrollIntoView({block:"center"});
      if (field.select) {field.focus(); field.select();}
      else {
        const range = document.createRange();
        range.selectNodeContents(field);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
      }
      el("notice").textContent = "Text selected. Use Copy on your device.";
    }
    timer = setTimeout(() => el("notice").textContent = "", 3000);
  };
}
