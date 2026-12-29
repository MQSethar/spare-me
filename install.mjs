#!/usr/bin/env node
// This installer only runs when explicitly invoked. No lifecycle scripts or runtime hooks.
import fs from "node:fs";
import path from "node:path";
import { homedir } from "node:os";
import { createHash, randomUUID } from "node:crypto";
import { fileURLToPath } from "node:url";

const home = homedir();
const codex = process.env.CODEX_HOME || path.join(home, ".codex");
const config = process.env.XDG_CONFIG_HOME || path.join(home, ".config");
const targets = new Map([
  ["codex", [codex, "AGENTS.md"]],
  ["opencode", [config, "opencode", "AGENTS.md"]],
  ["claude", [home, ".claude", "CLAUDE.md"]],
  ["gemini", [home, ".gemini", "GEMINI.md"]],
  ["antigravity", [home, ".gemini", "GEMINI.md"]],
  ["cursor", [process.cwd(), ".cursor", "rules", "spare-me.mdc"]],
  ["copilot", [process.cwd(), ".github", "copilot-instructions.md"]]
]);

const abort = message => { throw new Error(message); };
const hash = t => createHash("sha256").update(t).digest("hex");
const info = p => fs.lstatSync(p, {throwIfNoEntry: false});
function contents(p) {
  const st = info(p);
  if (!st) return "";
  if (!st.isFile() || st.nlink !== 1 || st.size > 1024 * 1024) abort("Unsafe file type, link or size: " + p);
  const raw = fs.readFileSync(p);
  if (raw.includes(0) || !Buffer.from(raw.toString()).equals(raw)) abort("Expected UTF-8 text: " + p);
  return raw.toString();
}

function run([tool, mode = "install", ...extra]) {
  if (!targets.has(tool) || !["install", "--check", "--remove", "--preview"].includes(mode) || extra.length)
    abort("Choose " + [...targets.keys()].join(", ") + ". Optional: --preview, --check or --remove.");
  const [base, ...rest] = targets.get(tool);
  if (!path.isAbsolute(base)) abort("Use an absolute configuration directory.");
  const dir = path.dirname(path.join(base, ...rest));
  for (let p = dir; p !== path.dirname(p); p = path.dirname(p))
    if (info(p)?.isSymbolicLink()) abort("Review linked folder manually: " + p);
  let file = path.join(base, ...rest);
  if (tool === "codex") {
    const override = path.join(base, "AGENTS.override.md");
    if (contents(override).trim()) {
      if (contents(file).includes("<!-- spare-me:")) {
        if (mode !== "--remove") abort("A Codex override hides the existing Spare Me block. Review " + file);
      } else file = override;
    }
  }
  const original = info(file);
  const old = contents(file);
  const prefix = tool === "cursor" ? "---\nalwaysApply: true\n---\n" : "";
  const prompt = contents(fileURLToPath(new URL("./chatgpt.txt", import.meta.url))).trim();
  if (!prompt || prompt.length > 1500) abort("Invalid prompt.");
  const pattern = /<!-- spare-me:(created|joined):([a-f0-9]{64}) -->\n([\s\S]*?)\n<!-- \/spare-me -->/g;
  const blocks = [...old.matchAll(pattern)];
  const block = blocks[0];
  if (blocks.length > 1 || (old.match(/<!-- \/?spare-me/g) || []).length !== blocks.length * 2 ||
      (block && hash(block[3]) !== block[2])) abort("Edited or duplicated Spare Me block. Review " + file);
  if (prefix && original && (!block || !old.startsWith(prefix))) abort("Existing Cursor rule. Review " + file);
  const kind = block?.[1] || (original ? "joined" : "created");
  const marker = "<!-- spare-me:" + kind + ":" + hash(prompt) + " -->\n" + prompt + "\n<!-- /spare-me -->";
  const start = block?.index;
  const end = block && start + block[0].length;
  const fresh = prefix + marker + "\n";
  let next = block ? old.slice(0, start) + marker + old.slice(end) :
    original ? old + "\n\n" + marker + "\n" : fresh;
  if (mode === "--preview") return console.log(file + "\n" + marker);
  if (mode === "--check" && next !== old) abort("Missing or outdated: " + file);
  if (mode === "--remove") {
    if (!block) return console.log("Already absent: " + file);
    if (kind === "created" && old === prefix + block[0] + "\n") next = null;
    else {
      const before = old.slice(0, start);
      next = (kind === "joined" ? before.replace(/\n\n$/, "") : before) + old.slice(end).replace(/^\n/, "");
    }
  }
  if (next === old) return console.log("Current: " + file);
  fs.mkdirSync(dir, {recursive: true, mode: 0o700});
  const tmp = file + "." + randomUUID();
  try {
    if (next !== null) fs.writeFileSync(tmp, next, {flag: "wx", mode: original ? original.mode & 0o777 : 0o600});
    if (info(file)?.ino !== original?.ino || contents(file) !== old) abort("Changed during setup. Retry.");
    if (next === null) fs.unlinkSync(file);
    else fs.renameSync(tmp, file);
  } finally { fs.rmSync(tmp, {force: true}); }
  console.log((mode === "--remove" ? "Removed from " : "Installed in ") + file + ". Start a new session.");
}
try { run(process.argv.slice(2)); } catch (e) { console.error(e.message); process.exitCode = 1; }
