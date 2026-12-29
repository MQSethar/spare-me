// Only the event name and the installed prompt are used. Do not read the host payload.
const event = process.argv[2];
if (event !== "SessionStart" && event !== "SubagentStart") process.exit(2);
const text = require("node:fs").readFileSync(require("node:path").join(__dirname, "..", "chatgpt.txt"), "utf8").trim();
process.stdout.write(JSON.stringify({
  hookSpecificOutput: {hookEventName: event, additionalContext: text}
}) + "\n");
