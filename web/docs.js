"use strict";
const menu = document.querySelector(".menu");
const toc = document.querySelector(".toc");
const items = [...toc.querySelectorAll("a")];
const heads = items.map(link => document.getElementById(link.hash.slice(1)));
const narrow = matchMedia("(max-width:950px)");
let current;
function toggle(open) {
  menu.setAttribute("aria-expanded", String(open));
  if (open && current) reveal(current);
}
function reveal(link) {
  const diff = link.getBoundingClientRect().top - toc.getBoundingClientRect().top;
  if (diff < 0 || diff + link.offsetHeight > toc.clientHeight)
    toc.scrollTop += diff - toc.clientHeight / 3;
}
function track() {
  if (menu.getAttribute("aria-expanded") === "true") return;
  const atEnd = window.scrollY + innerHeight >= document.documentElement.scrollHeight - 3;
  const n = atEnd ? heads.length - 1 :
    heads.reduce((active, h, i) => h.getBoundingClientRect().top <= 115 ? i : active, -1);
  const next = items[n];
  if (current === next) return;
  current?.removeAttribute("aria-current");
  current = next;
  current?.setAttribute("aria-current", "location");
  menu.querySelector("span").textContent = current?.textContent || "On this page";
  if (current && !narrow.matches && !toc.matches(":hover,:focus-within")) reveal(current);
}
menu.onclick = () => toggle(menu.getAttribute("aria-expanded") !== "true");
document.addEventListener("keydown", e => {
  if (e.key === "Escape" && menu.getAttribute("aria-expanded")==="true") {
    toggle(false);
    menu.focus();
  }
});
document.addEventListener("click", e => {
  if (!menu.contains(e.target)) toggle(false);
});
document.addEventListener("focusin", e => {
  if (!e.target.closest(".rail")) toggle(false);
});
toc.addEventListener("click", e => {
  if (e.target.closest("a")) toggle(false);
});
narrow.addEventListener("change", () => {toggle(false);track()});
window.addEventListener("scroll", track, {passive:true});
window.addEventListener("resize", track);
track();
