"""Exercise the local comparison in headless Chrome without third-party packages."""

import html
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
TEST = """
<script>
function expect(ok, message) { if (!ok) throw new Error(message); }
try {
  const click = s => {expect(document.querySelector(s), "missing control "+s); document.querySelector(s).click()};
  click("#test");
  expect($("#lab").open && tasks.length === 30, "trial dialog");
  for (let i=0; i<tasks.length; i++) {
    expect(trialText(0).startsWith("Be concise."+String.fromCharCode(10,10)) && trialText(1).startsWith(instructions), "conditions");
    expect(trialText(0).endsWith(tasks[i][1]) && trialText(1).endsWith(tasks[i][1]), "same question");
    click("#shuffle");
    expect($("#judge").hidden, "empty entries");
    fields[0].value="<img src=x>";
    fields[1].value="Test answer";
    click("#shuffle");
    expect(!$("#judge").hidden && !$("#judge img") && !$("#lab").querySelector("script"), "plain text");
    expect($("#lab").scrollWidth <= $("#lab").clientWidth, "lab overflow");
    click(["#chooseA","#chooseB","#both","#none"][i % 4]);
    expect($("#decision").textContent.includes("Your pick"), "trial verdict");
    click("#again");
    expect(fields.every(f=>!f.value) && trialCards.every(c=>!c.querySelector(".body").textContent), "cleared");
  }
  click("#lab .close");
  click("#get");
  expect($("#promptDialog").open && $("#paste").value === EXPECTED_CORE, "prompt");
  expect($("#download").href.startsWith("data:application/zip;base64,UEsD"), "zip");
  click("#promptDialog .close");
  click("#method");
  expect($("#about").open, "method");
  click("#about .close");
  expect($("#mode").value==="release" && cases.length===4, "current example set first");
  let shared;
  Object.defineProperty(navigator,"clipboard",{value:{writeText:value=>{shared=value}}});
  for (const mode of ["release","focus", "brief", "archive_full", "archive_compact", "skill", "compact", "revised_skill", "revised_compact"]) {
    $("#mode").value = mode;
    $("#mode").dispatchEvent(new Event("change"));
    const size = mode==="release" ? 4 : (mode.startsWith("archive_") || ["focus","brief"].includes(mode)) ? 12 : mode.startsWith("revised_") ? 6 : 16;
    expect(cases.length === size, "case count");
    for (let i = 0; i < size; i++) {
      expect($("#question").textContent === cases[i].prompt, "request " + i);
      expect(document.documentElement.scrollWidth <= window.innerWidth, "overflow " + i);
      expect(cards[0].querySelector(".badge").textContent === "Reply A", "hidden labels");
      expect(cards.every(card => card.querySelector(".body").textContent.length), "missing reply");
      click(["article:first-child button", "article:last-child button", "#tie", "#neither"][i % 4]);
      const attribution = mode==="release" ? " · "+cases[i].model : "";
      expect(!$("#review").hidden && cases[i].check && $("#check").textContent === cases[i].check+attribution, "review "+mode+" "+i);
      expect(cards.every(card => card.querySelector(".badge").textContent.includes(" · ")), "labels");
      expect(document.documentElement.scrollWidth <= window.innerWidth, "review overflow " + i);
      click("#next");
    }
    const scores = [...document.querySelectorAll("#scores b")].map(b => Number(b.textContent));
    expect(scores.length === 4 && scores[2] === Math.floor(size/4) && scores[3] === Math.floor(size/4), "scores");
    expect(scores.reduce((a,b) => a+b, 0) === size && !$("#summary").hidden, "total");
    click("#share");
    expect(shared==="https://mqsethar.github.io/spare-me/try.html"+(mode==="release"?"":"#"+mode),"share only public URL");
    const saveClick = HTMLAnchorElement.prototype.click;
    let exported = "";
    HTMLAnchorElement.prototype.click = function(){exported = this.href;};
    click("#save");
    HTMLAnchorElement.prototype.click = saveClick;
    expect(exported.startsWith("data:image/png;base64,") && exported.length > 2000, "PNG");
    click("#reset");
    expect($("#question").textContent === cases[0].prompt && $("#summary").hidden, "reset");
  }
  document.body.textContent = "BROWSER_PASS "+window.innerWidth;
} catch (error) { document.body.textContent = "BROWSER_FAIL " + error; }
</script>
"""


LANDING = """
<script>
(async()=>{
try {
  const check = (ok, message) => {if(!ok) throw Error(message)};
  check(el("prompt").value === EXPECTED_CORE && el("prompt").value.length <= 1500,"prompt");
  check(el("command").textContent.includes("skills add MQSethar/spare-me"),"source");
  check(modes[0].getAttribute("aria-controls")==="chat" && !el("chat").hidden,"chat first");
  check(document.querySelector("[data-device][aria-pressed=true]").dataset.device === (innerWidth<=720?"phone":"computer"),"device default");
  check(JSON.parse(document.querySelector('script[type="application/ld+json"]').textContent).name==="Spare Me","SEO identity");
  for (const name of ["chatgpt","gemini","claude","grok","other"]){
    picker.value=name;
    picker.dispatchEvent(new Event("change"));
    for(const btn of deviceButtons){
      btn.click();
      const path=el("directions").textContent;
      const expected=name==="chatgpt"?(btn.dataset.device==="phone"?"Customize ChatGPT":"Personalization")
            :name==="gemini"?"Personal Intelligence":name==="claude"?"Your Claude":"custom instructions";
      check(path.includes(expected) && path.toLowerCase().includes("paste"),"missing setup "+name);
      check(document.documentElement.scrollWidth<=innerWidth,"setup width "+name);
    }
  }
  const star=el("stars");
  check(star.hidden && star.parentElement.href==="https://github.com/MQSethar/spare-me","GitHub destination");
  await showStars(async()=>({ok:false}));
  await showStars(async()=>({ok:true,json:async()=>({stargazers_count:"unavailable"})}));
  check(star.hidden,"no invented count");
  for (const n of [0,1,123456]){
    let safe=false;
    await showStars(async (url,options)=>{
      safe=url==="https://api.github.com/repos/MQSethar/spare-me" && options.credentials==="omit" && options.referrerPolicy==="no-referrer";
      return {ok:true,json:async()=>({stargazers_count:n})};
    });
    check(safe && !star.hidden && star.textContent===n.toLocaleString("en-US"),"public star count");
    check(document.documentElement.scrollWidth<=innerWidth,"star button width");
  }
  await showStars(async()=>{throw Error("offline")});
  check(star.textContent==="123,456","offline retention");
  for(const btn of modes){
    btn.click();
    check(document.querySelectorAll(".panel:not([hidden])").length===1,"selected panel count");
    check(!el(btn.getAttribute("aria-controls")).hidden,"wrong panel");
    check(document.documentElement.scrollWidth<=window.innerWidth,"width at "+btn.textContent);
  }
  choose("agents");
  const brand=document.querySelector("footer span").getBoundingClientRect();
  const footerLink=document.querySelector("footer>a").getBoundingClientRect();
  check(brand.right+8<=footerLink.left || brand.bottom+8<=footerLink.top,"footer spacing");
  check(document.querySelector("#command span").getClientRects().length===1,"repository wrap");
  for(const button of choices){
    button.click();
    check(!el(button.getAttribute("aria-controls")).hidden, "example selection");
    check(document.querySelectorAll(".example section:not([hidden])").length===1, "example count");
  }
  check(document.querySelectorAll("a.btn[download]").length===3,"missing downloads");
  check(new Set([...document.querySelectorAll(".available a")].map(a=>a.host)).size===6,"verified destinations");
  const trigger = id => document.querySelector('[data-copy="'+id+'"]').onclick();
  let copied="";
  Object.defineProperty(navigator, "clipboard", {value:{writeText:async value=>{copied=value}}});
  choose("agents");
  for(const id of ["command","prompt"]){
    await trigger(id);
    check(copied===(el(id).value||el(id).textContent),"copy value");
  }
  check(!el("chat").hidden && el("copy-note").textContent.trim()==="Copied","copy leads to setup");
  for(const box of document.querySelectorAll(".help details")){
    box.open=true;
    check(document.documentElement.scrollWidth<=innerWidth,"faq width");
  }
  choose("agents");
  navigator.clipboard.writeText=async()=>{throw Error("permission denied")};
  await trigger("command");
  check(window.getSelection().toString()===el("command").textContent,"command selection");
  await trigger("prompt");
  check(el("plain").open&&!el("chat").hidden&&el("prompt").selectionEnd===el("prompt").value.length,"fallback");
  document.body.textContent="BROWSER_PASS "+window.innerWidth;
} catch(error){document.body.textContent="BROWSER_FAIL "+error}
})();
</script>
"""


def exercise(browser, filename, tests, label, static=False):
    page = (ROOT / "_site" / filename).read_text(encoding="utf-8")
    if static:
        page = page.replace('<script src="site.js"></script>', '')
        page = page.replace("<noscript>", "").replace("</noscript>", "")
    with TemporaryDirectory() as work:
        for asset in ("site.js", "site.css", "docs.js", "docs.css"):
            shutil.copy(ROOT / "_site" / asset, work)
        shutil.copytree(ROOT / "_site/assets", Path(work) / "assets")
        page = page.replace("script-src 'self'", "script-src 'self' 'unsafe-inline'")
        target = Path(work) / "test.html"
        # Headless Chrome can clamp the outer window to 500px. The frame has
        # an exact CSS viewport and shares this local file's base URL.
        document = html.escape(page.replace("</body>", tests + "</body>"), quote=True)
        for width in ((320, 390, 680, 768, 1280) if filename != "try.html" else (320, 390, 1280)):
            target.write_text(
                '<!doctype html><style>*{margin:0;border:0}</style><body>'
                f'<iframe width="{width}" height="850" srcdoc="{document}"></iframe>'
                '<script>window.onload=()=>{const frame=document.querySelector("iframe");'
                'document.body.textContent=frame.contentDocument.body.textContent.trim()};</script>',
                encoding="utf-8")
            run = subprocess.run([
                browser, "--headless", "--disable-gpu", "--disable-background-networking",
                "--no-first-run", f"--user-data-dir={work}/profile", "--dump-dom",
                f"--window-size={max(550,width)},900", "--hide-scrollbars", target.as_uri()
            ], capture_output=True, timeout=40, text=True, encoding="utf-8")
            if run.returncode or f"<body>BROWSER_PASS {width}</body>" not in run.stdout:
                raise SystemExit(f"{width}px failed. {run.stdout[-300:]} {run.stderr[-500:]}")
            print(f"{width}px passed {label}.")


def main():
    browser = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    if not browser:
        raise SystemExit("Set CHROME to the path of a working Chrome or Chromium executable.")
    core = json.dumps((ROOT / "chatgpt.txt").read_text(encoding="utf-8").strip())
    exercise(browser, "index.html", LANDING.replace("EXPECTED_CORE", core), "setup pages")
    page = (ROOT / "_site/index.html").read_text(encoding="utf-8")
    if page.count("<blockquote>") != 3 or not all(t in page for t in ('href="chatgpt.txt"', 'href="spare-me.zip"', '<code id="command"')):
        raise SystemExit("Static setup or example fallback missing")
    # Exercise the static homepage without loading any application scripts.
    exercise(browser, "index.html", """<script>
      const readable = [".example blockquote", "#command", "a[download]", "a[href='chatgpt.txt']"];
      document.body.textContent = readable.every(s => document.querySelector(s)?.getClientRects().length)
          && document.documentElement.scrollWidth<=innerWidth
          ? "BROWSER_PASS "+innerWidth : "BROWSER_FAIL static";
      </script>""", "static page", static=True)
    for filename in ("guide.html", "research.html", "publish.html"):
        exercise(browser, filename, """<script>
        try {
          if(document.documentElement.scrollWidth>window.innerWidth || !document.querySelector("h1")) throw Error("width");
          if(document.querySelector("#chat")){
            if(!document.querySelector("#short") || !document.querySelector("[data-copy=short]") ||
              !document.querySelector("#save-for-future-chats") ||
              el("trial").value!==el("short").value+String.fromCharCode(10,10)+document.querySelector("blockquote").textContent) throw Error("guide copy or old link");
          }
          if(items.length!==document.querySelectorAll("article h2,article h3").length || heads.includes(null)) throw Error("contents");
          if(narrow.matches){
            menu.click();
            if(!toc.offsetHeight) throw Error("menu");
            // A srcdoc fragment would load the outer test shell into itself.
            items[1].addEventListener("click", e => e.preventDefault(), {once:true});
            items[1].click();
            if(toc.offsetHeight) throw Error("close");
          }else if(getComputedStyle(menu.parentNode).position!=="sticky") throw Error("sidebar");
          heads[1].scrollIntoView();
          track();
          if(!document.querySelector(".toc [aria-current]")) throw Error("current heading");
          document.body.textContent="BROWSER_PASS "+window.innerWidth;
        } catch(error){document.body.textContent="BROWSER_FAIL "+error}
        </script>""", filename)
    exercise(browser, "try.html", TEST.replace("EXPECTED_CORE", core), "all nine comparisons and PNG export")


if __name__ == "__main__":
    main()
