"use strict";

const el = id => document.getElementById(id);
const modes = [...document.querySelectorAll(".tabs button")];
const choices = [...document.querySelectorAll(".choices button")];
const deviceButtons = [...document.querySelectorAll("[data-device]")];
const picker = el("app");

function choose(id, group = modes) {
  if (!group.some(button => button.getAttribute("aria-controls") === id)) return false;
  for (const button of group) {
    const panel = button.getAttribute("aria-controls");
    button.setAttribute("aria-pressed", String(panel === id));
    el(panel).hidden = panel !== id;
  }
  return true;
}

// Stable links can take someone straight to their app, e.g. #gemini.
function linkTo(id) {
  if (location.protocol !== "file:" && window.top === window.self) {
    history.replaceState(null, "", "#" + id);
  }
}
function route() {
  const id = location.hash.slice(1);
  if ([...picker.options].some(option => option.value === id)) {
    picker.value = id;
    directions();
    choose("chat");
  } else if (!choose(id)) return;
  el("install").scrollIntoView();
}
function chatLink() {
  return picker.value === "other" ? "chat" : picker.value;
}

const settings = {
  chatgpt: {
    url: "https://chatgpt.com/",
    computer: "Settings / Personalization / Custom instructions / ChatGPT",
    phone: "Settings / Customize ChatGPT / Custom Instructions",
    hint: "Turn customization on if asked."
  },
  claude: {
    url: "https://claude.ai/",
    computer: "Profile / Settings / Your Claude / Instructions",
    phone: "Menu / Profile / Settings / Your Claude / Instructions",
    hint: "In older layouts, look under Account for Instructions for Claude."
  },
  gemini: {
    url: "https://gemini.google.com/",
    computer: "Settings / Personal Intelligence / Instructions for Gemini / Add",
    phone: "Menu / Profile / Personal Intelligence / Instructions for Gemini / Add",
    hint: "If your menu shows Settings instead of Profile, start there."
  },
  grok: {url: "https://grok.com/"}
};

function directions(device = document.querySelector("[data-device][aria-pressed=true]").dataset.device) {
  for (const btn of deviceButtons) {
    btn.setAttribute("aria-pressed", String(device === btn.dataset.device));
  }
  const info = settings[picker.value];
  const box = el("directions");
  box.replaceChildren();
  const line = document.createElement("p");
  if (info) {
    const open = document.createElement("a");
    open.href = info.url;
    open.target = "_blank";
    open.rel = "noopener noreferrer";
    open.textContent = "Open " + picker.selectedOptions[0].text;
    line.append(open, info[device] ? " and follow this path." : " and look for custom instructions in settings.");
  } else {
    line.textContent = "Look for custom instructions or personal preferences in your AI app’s settings.";
  }
  box.append(line);
  if (info?.[device]) {
    const steps = document.createElement("ol");
    steps.className = "path";
    for (const step of info[device].split(" / ")) {
      const li = document.createElement("li");
      li.textContent = step;
      steps.append(li);
    }
    box.append(steps);
  }
  const finish = document.createElement("p");
  finish.textContent = info?.[device]
    ? "Paste below anything you want to keep. Save, then open a new chat."
    : "If available, add the note after your existing preferences and save. Otherwise, paste it into each new chat.";
  box.append(finish);
  if (info?.hint) {
    const hint = document.createElement("small");
    hint.textContent = picker.value === "chatgpt" && device === "phone"
      ? "Turn customization on. You can leave Personality as it is."
      : info.hint;
    box.append(hint);
  }
}

if (modes.length) {
  for (const group of [modes, choices]) {
    for (const button of group) {
      button.onclick = () => {
        const id = button.getAttribute("aria-controls");
        choose(id, group);
        if (group === modes) linkTo(id === "chat" ? chatLink() : id);
      };
    }
  }
  for (const btn of deviceButtons) btn.onclick = () => directions(btn.dataset.device);
  picker.onchange = () => { directions(); linkTo(chatLink()); };
  choose("chat");
  choose("case-0", choices);
  directions(matchMedia("(max-width: 720px), (pointer: coarse)").matches ? "phone" : "computer");
  el("size").textContent = el("prompt").value.length + " characters";
  window.addEventListener("hashchange", route);
  route();
}
document.documentElement.classList.add("active");

let timer;
for (const button of document.querySelectorAll("[data-copy]")) {
  button.onclick = async () => {
    const field = el(button.dataset.copy);
    clearTimeout(timer);
    try {
      await navigator.clipboard.writeText(field.value || field.textContent);
      if (button.id === "start") {
        choose("chat");
        linkTo(chatLink());
        el("install-title").focus({preventScroll:true});
        el("install").scrollIntoView();
      }
      if (field.id === "prompt") el("copy-note").querySelector("span").textContent = "Copied";
      el("notice").textContent = field.id === "prompt" ? "Copied. Choose your app to see where to paste."
        : field.id === "trial" ? "Both copied. Paste and send in a new chat." : "Copied";
    } catch {
      if (field === el("prompt")) {
        choose("chat");
        el("copy-note").querySelector("span").textContent = "Copy instructions";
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
    timer = setTimeout(() => {
      el("notice").textContent = "";
      if (el("copy-note")) el("copy-note").querySelector("span").textContent = "Copy instructions";
    }, 3500);
  };
}

// A missing count never disables the link. Only GitHub can accept the visitor's star.
async function showStars(request = fetch) {
  const count = el("stars");
  try {
    const response = await request("https://api.github.com/repos/MQSethar/spare-me",
      {credentials:"omit", referrerPolicy:"no-referrer"});
    if (!response.ok) return;
    const {stargazers_count: value} = await response.json();
    if (!Number.isSafeInteger(value) || value < 0) return;
    count.textContent = value.toLocaleString("en-US");
    count.hidden = false;
    count.parentElement.setAttribute("aria-label", "Star Spare Me on GitHub (" +
      count.textContent + (value === 1 ? " star" : " stars") + ", opens a new tab)");
  } catch { /* Offline, blocked or rate limited. Keep the last verified count, if any. */ }
}
if (el("stars") && location.protocol === "https:") {
  showStars();
  let last = Date.now();
  window.addEventListener("pageshow", e => { if (e.persisted) showStars(); });
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden && Date.now() - last > 30000) {
      last = Date.now();
      showStars();
    }
  });
}
