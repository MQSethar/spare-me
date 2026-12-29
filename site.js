"use strict";
const el = id => document.getElementById(id);
const modes = [...document.querySelectorAll(".tabs button")];
const choices = [...document.querySelectorAll(".choices button")];

function choose(id, group = modes) {
  if (!group.some(button => button.getAttribute("aria-controls") === id)) return false;
  for (const button of group) {
    const panel = button.getAttribute("aria-controls");
    button.setAttribute("aria-pressed", String(panel === id));
    el(panel).hidden = panel !== id;
  }
  return true;
}
for (const group of [modes, choices]) {
  for (const button of group) {
    button.onclick = () => {
      const id = button.getAttribute("aria-controls");
      choose(id, group);
      if (group === modes && location.protocol !== "file:") history.replaceState(null, "", "#" + id);
    };
  }
}
function route() {
  if (choose(location.hash.slice(1))) el("install").scrollIntoView();
}
if (modes.length) {
  choose("agents");
  choose("case-0", choices);
  el("size").textContent = el("prompt").value.length + " characters";
  window.addEventListener("hashchange", route);
}
document.documentElement.classList.add("active");
route();

let timer;
for (const button of document.querySelectorAll("[data-copy]")) {
  button.onclick = async () => {
    const field = el(button.dataset.copy);
    clearTimeout(timer);
    try {
      await navigator.clipboard.writeText(field.value || field.textContent);
      el("notice").textContent = field.id === "prompt" ? "Prompt copied. Paste it above your question." : "Copied";
    } catch {
      if (field === el("prompt")) {
        choose("chat");
        el("plain").open = true;
      }
      const details = field.closest("details");
      if (details) details.open = true;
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
