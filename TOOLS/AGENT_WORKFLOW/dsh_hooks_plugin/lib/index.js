/**
 * dsh-excavatrice-hooks — renvoi DSH vers les hooks communs du projet.
 *
 * Aucune regle ici : avant chaque outil (`tools/pre-execute`), le plugin transmet l'appel a
 * TOOLS/AGENT_WORKFLOW/scripts/hook_entry.py (source unique, comme Claude Code, Codex et AGY).
 * Code de sortie 2 -> refus avec le message du hook (phrase exacte a donner par l'exploitant).
 * Le dernier message de l'exploitant (evenement de session `user/message`) est transmis pour
 * enregistrer la phrase "VALIDE ...". Erreur du plugin ou du script = on laisse passer (regle du projet).
 */
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const name = "dsh-excavatrice-hooks";

function defaultEntry() {
  const here = path.dirname(fs.realpathSync(fileURLToPath(import.meta.url)));
  return path.resolve(here, "..", "..", "scripts", "hook_entry.py");
}

function textOf(content) {
  if (typeof content === "string") return content;
  if (Array.isArray(content)) {
    return content.map((b) => (typeof b === "string" ? b : b && typeof b.text === "string" ? b.text : "")).join("\n");
  }
  return "";
}

function lastUserText(agent) {
  try {
    const events = agent && agent.session && agent.session.events;
    if (!events) return "";
    for (let i = events.length - 1; i >= 0; i--) {
      const ev = events[i];
      if (ev && ev.type === "user/message") {
        const data = ev.data || {};
        return textOf(data.content !== undefined ? data.content : data.text !== undefined ? data.text : data);
      }
    }
  } catch {
    /* jamais bloquant */
  }
  return "";
}

function runHook(config, payload) {
  return new Promise((resolve) => {
    let settled = false;
    const done = (value) => { if (!settled) { settled = true; resolve(value); } };
    let child;
    try {
      child = spawn(config.python || "python", [config.hookEntry || defaultEntry(), "--cli", "dsh", "pre-tool"], {
        windowsHide: true,
      });
    } catch {
      return done({ code: 0, err: "" });
    }
    let err = "";
    child.stderr.on("data", (d) => { err += d.toString("utf8"); });
    child.on("error", () => done({ code: 0, err: "" }));
    child.on("close", (code) => done({ code, err }));
    const timer = setTimeout(() => { try { child.kill(); } catch { /* */ } done({ code: 0, err: "" }); },
      Number(config.timeoutMs) || 15000);
    child.on("close", () => clearTimeout(timer));
    child.stdin.end(JSON.stringify(payload), "utf8");
  });
}

export function apply(ctx, config = {}) {
  ctx.on("tools/pre-execute", async (exec, next) => {
    try {
      const payload = {
        conversationId: (exec.agent && exec.agent.id) || "",
        toolCall: { name: exec.name, args: exec.arguments || {} },
        lastUserInput: lastUserText(exec.agent),
      };
      const { code, err } = await runHook(config, payload);
      if (code === 2) {
        return { kind: "deny", reason: (err || "").trim() || "Bloque par les hooks du projet." };
      }
    } catch {
      /* erreur du plugin : on laisse passer */
    }
    return next();
  });
}
