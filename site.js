"use strict";
const el = id => document.getElementById(id);
const modes = [...document.querySelectorAll(".tabs button")];
function choose(id) {
  if (!modes.some(button => button.getAttribute("aria-controls") === id)) return false;
  for (const button of modes) {
    const panel = button.getAttribute("aria-controls");
    button.setAttribute("aria-pressed", String(panel === id));
    el(panel).hidden = panel !== id;
  }
  return true;
}
for (const button of modes) {
  button.onclick = () => {
    const id = button.getAttribute("aria-controls");
    choose(id);
    if (location.protocol !== "file:") history.replaceState(null, "", "#" + id);
  };
}
function route() {
  if (choose(location.hash.slice(1))) el("install").scrollIntoView();
}
window.addEventListener("hashchange", route);
route();
el("size").textContent = el("prompt").value.length + " characters";
const examples = JSON.parse(el("examples").textContent);
let index = 0;
function move(step) {
  index = (index + examples.length + step) % examples.length;
  ["ask", "long", "answer"].forEach((id,i) => el(id).textContent = examples[index][i]);
}
move(0);
el("prev").onclick = () => move(-1);
el("next").onclick = () => move(1);
let timer;
for (const button of document.querySelectorAll("[data-copy]")) {
  button.onclick = async () => {
    const field = el(button.dataset.copy);
    clearTimeout(timer);
    try {
      await navigator.clipboard.writeText(field.value || field.textContent);
      el("notice").textContent = field.id === "prompt" ? "Prompt copied. Paste it above your question." : "Command copied";
    } catch {
      if (field === el("prompt")) {
        choose("chat");
        el("plain").open = true;
      }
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
    timer = setTimeout(() => el("notice").textContent = "", 3200);
  };
}
