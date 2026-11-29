#!/usr/bin/env python3
"""Point d'entree UNIQUE des hooks du projet (Claude Code, Codex, AGY, git).

Les regles sont dans TOOLS/AGENT_WORKFLOW/config/hooks_policy.json (source unique).
Chaque CLI ne contient qu'un renvoi :  python hook_entry.py --cli <cli> <evenement>

Evenements :
  prompt      message de l'exploitant : enregistre les phrases "VALIDE ..." (+ fiche de demarrage)
  pre-tool    avant un outil : zones protegees, worktree, contournements, commandes git destructives
  stop        fin de tour : lot declare termine avec controles rouges
  commit-msg  (git) commit propre avec controles rouges ; checkpoint = libre
  pre-push    (git) push force

Principe (exploitant, 2026-11-28) : un blocage fait DEMANDER une phrase exacte ; une fois donnee,
la zone reste autorisee pour la session. Garde ANTI-ACCIDENT, pas barriere de securite.
Erreur interne du hook = on laisse passer et on journalise (jamais de blocage sur un bug d'outil).
Revue de code DeepSeek + GLM du 2026-11-29 : corrections marquees [DSn] / [GLMn].
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("HOOK_ROOT") or SCRIPTS.parents[2]).resolve()
POLICY_PATH = Path(os.environ.get("HOOK_POLICY")
                   or SCRIPTS.parent / "config" / "hooks_policy.json")
STATE_DIR = Path(os.environ.get("HOOK_STATE_DIR")
                 or Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "ExcavatriceDragage" / "hooks")
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

PATCH_FILE = re.compile(r"^\*\*\* (?:Update|Add|Delete) File:\s*(.+?)\s*$|^\*\*\* Move to:\s*(.+?)\s*$", re.M)
PATH_KEYS = ("file_path", "filepath", "path", "notebook_path", "target_file", "targetfile",
             "absolutepath", "file", "destination")
CMD_KEYS = ("command", "commandline", "cmd")
WRITE_TOOL = re.compile(r"write|edit|replace|patch|create|delete|remove|move|rename|notebook|save|"
                        r"copy|upload|import|extract|duplicate|sync|download|mkdir|append|insert", re.I)  # [DS17]
# Cible d'ecriture dynamique (f="CODE/x.st"; ... >> "$f") : test reel du 2026-11-28.
DYNAMIC_TARGET = re.compile(
    r"(?<![0-9&<>])>{1,2}\s*[\"']?\$|"
    r"\b(?:Set-Content|Add-Content|Out-File|Tee-Object|Copy-Item|Move-Item|Remove-Item|tee|cp|mv|rm)\b[^;|&\n]*\$\{?\w|"
    r"\bsed\s+-i\b|\bperl\s+-[a-z]*i", re.I)
PATH_TOKEN = re.compile(r"[\"']?[A-Za-z0-9_.:~$%{}\\/-]*[\\/][A-Za-z0-9_.\\/-]+[\"']?")
REDIRECT = re.compile(r"(?:\d|&)?>{1,2}\|?\s*(\"[^\"]+\"|'[^']+'|[^\s;|&<>]+)")  # [DS5][DS28] y compris 2> &> >|
CD_DIR = re.compile(r"(?:\bcd|\bpushd|\bSet-Location|\bsl)\s+[\"']?([^\s;&|\"']+)|\bgit\s+-C\s+[\"']?([^\s;&|\"']+)", re.I)  # [DS3]
VERB_START = r"(?:^|(?<=[\s;&|(]))"  # un verbe commence une commande ou suit un espace/separateur
COPY_VERB = re.compile(VERB_START + r"(?:copy|xcopy|robocopy)(?=\s)([^;|&\n]*)", re.I)               # [DS14] destination
MOVE_VERB = re.compile(VERB_START + r"(?:move|ren|rename|mv|Move-Item|Rename-Item|rd|rmdir|md|mkdir)(?=\s)([^;|&\n]*)", re.I)  # [DS14][DS15]
ROOT_WIPE = re.compile(VERB_START + r"(?:rm|del|erase|rmdir|rd|Remove-Item)(?=\s)[^;|&\n]*\s(?:\.|\*|\./\*|\.\\\*|\./|\.\\)(?:\s|$)", re.I)  # [DS2]
COMMIT_NOVERIFY = re.compile(r"\bgit\b[^;|&\n]*\bcommit\b[^;|&\n]*\s-(?!-)[A-Za-z]*n[A-Za-z]*(?=\s|$)")  # [DS7][GLM5]
GIT_DESTRUCTIVE = re.compile(r"\bgit\b[^;|&\n]*\b(?:clean\s+-[a-z]*f|reset\s+--hard|checkout\s+--\s+\.(?:\s|$)|"
                             r"restore\s+(?:--\S+\s+)*\.(?:\s|$)|stash\s+(?:drop|clear))", re.I)
INLINE_SCRIPT_WRITE = re.compile(  # test A/B du 2026-11-29 : python -c "open(...,'a').write(...)" passait
    r"\b(?:python3?|py|node|deno|ruby|perl)(?:\.exe)?\b[^;&|\n]*\s-(?:c|e)\b.*?"
    r"(?:open\([^)]*['\"][rwa+xb]*[wax+][rwa+xb]*['\"]|write_text|write_bytes|\.write\(|shutil\.(?:copy|move)|"
    r"os\.(?:replace|rename|remove|unlink)|writeFileSync|appendFileSync|copyFileSync|renameSync|unlinkSync)",
    re.I | re.S)
WORKTREE_ADD = re.compile(r"\bgit\b[^;|&\n]*\bworktree\s+add\b", re.I)                # [GLM6]


# ---------------------------------------------------------------- etat local
def load_policy() -> dict:
    return json.loads(POLICY_PATH.read_text(encoding="utf-8-sig"))  # [DS27] BOM Notepad


def _state_file(cli: str, session: str) -> Path:
    digest = hashlib.sha256(f"{cli}|{session or 'nosession'}".encode("utf-8")).hexdigest()[:20]  # [DS31]
    return STATE_DIR / f"session_{cli}_{digest}.json"


def _read(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _write(path: Path, data: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")  # [DS30] un temporaire par processus
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def log(entry: dict) -> None:
    try:
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        entry["at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        with (STATE_DIR / "decisions.jsonl").open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError:
        pass


# ---------------------------------------------------------------- phrases
GLOBAL_KEYS = ("commit", "push_force")


def all_phrases(policy: dict) -> dict:
    """phrase -> cle (zone id ou evenement)."""
    found = {z["phrase"]: z["id"] for z in policy["zones"] if z.get("phrase")}
    found.update({e["phrase"]: key for key, e in policy["events"].items()})
    return found


def record_prompt(cli: str, session: str, prompt: str, policy: dict) -> list[str]:
    """Enregistre les phrases exactes (seules sur une ligne). Une phrase n'ouvre que ce qui a ete
    bloque AVANT elle ; commit / push force sont globaux (le hook git n'a pas de session) [DS25]."""
    phrases = all_phrases(policy)
    lines = {line.strip() for line in str(prompt or "").splitlines()}
    granted = []
    now = time.time()
    path = _state_file(cli, session)
    state = _read(path)
    glob_path = STATE_DIR / "global_approvals.json"
    glob = _read(glob_path)
    for phrase, key in phrases.items():
        if phrase not in lines:
            continue
        if key in GLOBAL_KEYS:
            blocked_at = glob.get("blocks", {}).get(key)
            if blocked_at and blocked_at <= now:
                glob.setdefault("granted", {})[key] = now
                granted.append(phrase)
            continue
        blocked_at = state.get("blocks", {}).get(key)
        if blocked_at and blocked_at <= now:
            state.setdefault("granted", {})[key] = now
            granted.append(phrase)
    if granted:
        _write(path, state)
        _write(glob_path, glob)
    return granted


def is_granted(cli: str, session: str, key: str) -> bool:
    state = _read(_state_file(cli, session))
    granted = state.get("granted", {}).get(key)
    blocked = state.get("blocks", {}).get(key)
    return bool(granted and blocked and granted >= blocked)


def note_block(cli: str, session: str, key: str) -> None:
    path = _state_file(cli, session)
    state = _read(path)
    state.setdefault("blocks", {}).setdefault(key, time.time())
    _write(path, state)


def note_global_block(key: str) -> None:
    path = STATE_DIR / "global_approvals.json"
    data = _read(path)
    data.setdefault("blocks", {})[key] = time.time()
    data.get("granted", {}).pop(key, None)
    _write(path, data)


def global_granted(key: str, ttl_minutes: int, consume: bool, phrase: str = "") -> bool:
    env = (os.environ.get("HOOK_VALIDE") or "").strip().upper()
    if env and env in (key.upper(), phrase.upper()):
        return True  # exploitant en terminal, hors agent (l'agent ne peut pas le poser : shell_bypass)
    path = STATE_DIR / "global_approvals.json"
    data = _read(path)
    at = data.get("granted", {}).get(key)
    ok = bool(at and time.time() - at <= ttl_minutes * 60)
    if ok and consume:  # [GLM12] commit : fenetre TTL ; push force : usage unique
        data["granted"].pop(key, None)
        _write(path, data)
    return ok


# ---------------------------------------------------------------- analyse d'un outil
def _walk(value, out_paths: list, out_cmds: list, key: str = "") -> None:
    if isinstance(value, dict):
        for sub_key, sub in value.items():
            _walk(sub, out_paths, out_cmds, str(sub_key).lower())
    elif isinstance(value, list):
        for sub in value:
            _walk(sub, out_paths, out_cmds, key)
    elif isinstance(value, str) and value.strip():
        if key in CMD_KEYS:
            out_cmds.append(value)
        elif key in PATH_KEYS:
            out_paths.append(value)


def _args(text: str) -> list[str]:
    """Arguments positionnels : sans options (-x, --x) ni commutateurs Windows (/s, /q, /E)."""
    return [t.strip("\"'") for t in re.split(r"\s+", text.strip())
            if t and not t.startswith("-") and not re.fullmatch(r"/[A-Za-z]{1,3}", t)]


def shell_written(command: str, sweep: bool = True) -> list[str]:
    """Chemins ecrits par une commande shell (analyse lexicale, garde anti-accident)."""
    found: list[str] = []
    try:
        import hook_shell_scope_guard as shell
        found.extend(shell.written_paths(command))
    except Exception:
        pass
    found.extend(m.group(1).strip("\"'") for m in REDIRECT.finditer(command)
                 if m.group(1) not in ("&1", "&2") and not m.group(1).startswith("&"))
    for match in COPY_VERB.finditer(command):
        tokens = _args(match.group(1))
        if tokens:
            found.append(tokens[-1])
    for match in MOVE_VERB.finditer(command):
        found.extend(_args(match.group(1)))
    if sweep and (DYNAMIC_TARGET.search(command) or INLINE_SCRIPT_WRITE.search(command)):
        found.extend(m.strip("\"'") for m in PATH_TOKEN.findall(command))
    if found or DYNAMIC_TARGET.search(command):  # [DS3] ecriture apres cd/Set-Location/git -C
        for match in CD_DIR.finditer(command):
            found.append((match.group(1) or match.group(2)).rstrip("/\\") + "/")
    return found


def tool_targets(tool_name: str, tool_input: dict) -> tuple[list[str], list[str]]:
    """(chemins ecrits, commandes shell) quel que soit le CLI."""
    paths: list[str] = []
    cmds: list[str] = []
    _walk(tool_input or {}, paths, cmds)
    if tool_name == "str_replace_editor":  # DSH : "command" = sous-commande (view/create/str_replace), pas du shell
        cmds = []
        if str((tool_input or {}).get("command") or "").lower() == "view":
            paths = []
    if not WRITE_TOOL.search(tool_name):
        paths = []  # outil de lecture (Read, view_file, grep...) : seuls ses chemins ecrits comptent
    if tool_name == "apply_patch":  # Codex : le patch nomme ses fichiers
        text = "\n".join(cmds)
        cmds = []
        for match in PATCH_FILE.finditer(text):
            paths.append(match.group(1) or match.group(2))
    for command in cmds:
        paths.extend(shell_written(command))
    return paths, cmds


def _tool_field_paths(tool_name: str, tool_input: dict) -> list[str]:
    """Chemins ecrits par les champs de l'outil lui-meme (Write, edit, apply_patch...), hors shell."""
    paths: list[str] = []
    _walk(tool_input or {}, paths, [])
    if tool_name == "apply_patch":
        return [m.group(1) or m.group(2) for m in PATCH_FILE.finditer(str((tool_input or {}).get("command") or ""))]
    return paths if WRITE_TOOL.search(tool_name) else []


def relative(raw: str) -> str | None:
    """Chemin relatif au depot (posix) ; '' = racine ; None si hors depot."""
    text = str(raw or "").strip().strip("\"'")
    if not text:
        return None
    if re.match(r"^(?:\$\{?\w+\}?|\$env:\w+|%\w+%)[\\/]", text, re.I):  # [DS6] $VAR/CODE/x
        text = re.split(r"[\\/]", text, maxsplit=1)[1]
    candidate = Path(text)
    if not candidate.is_absolute():
        candidate = ROOT / candidate
    try:
        resolved = candidate.resolve()
    except OSError:
        resolved = candidate
    try:
        rel = resolved.relative_to(ROOT).as_posix()
        return "" if rel == "." else rel
    except ValueError:
        try:
            rel = os.path.relpath(os.path.normcase(str(resolved)), os.path.normcase(str(ROOT)))  # [DS42]
        except ValueError:
            return None
        return None if rel.startswith("..") else ("" if rel == "." else rel.replace("\\", "/"))


def zone_of(rel: str, policy: dict) -> dict | None:
    low = rel.casefold().rstrip("/")
    for zone in policy["zones"]:
        for pattern in zone["globs"]:
            pat = pattern.casefold()
            if fnmatch.fnmatchcase(low, pat) or (pat.endswith("/**") and low == pat[:-3]):
                return zone
    return None


def touches_state(paths: list[str]) -> bool:
    """[GLM19] seules les ECRITURES vers l'etat des approbations sont refusees (lire reste possible)."""
    marker = str(STATE_DIR).casefold().replace("\\", "/")
    blobs = [p.casefold().replace("\\", "/") for p in paths]
    return any(marker in blob or "excavatricedragage/hooks" in blob for blob in blobs)


def is_worktree(tool_name: str, tool_input: dict, cmds: list[str]) -> bool:
    if tool_name == "EnterWorktree":
        return True
    if tool_name == "Agent" and str((tool_input or {}).get("isolation") or "") == "worktree":
        return True
    return any(WORKTREE_ADD.search(c) for c in cmds)


# ---------------------------------------------------------------- sorties
def emit(stream, text: str) -> None:
    """Ecrit en UTF-8 quel que soit l'encodage de la console Windows (cp1252 plantait sur ◆ ●)."""
    data = (text if text.endswith("\n") else text + "\n").encode("utf-8")
    buffer = getattr(stream, "buffer", None)
    if buffer is not None:
        buffer.write(data)
        buffer.flush()
    else:
        stream.write(data.decode("utf-8"))


def read_stdin() -> str:
    """Les CLI envoient de l'UTF-8 ; la console Windows lirait en cp1252 ("terminé" -> "terminÃ©",
    marqueur de fin de lot jamais reconnu : bug trouve par le test reel du 2026-11-29)."""
    buffer = getattr(sys.stdin, "buffer", None)
    if buffer is not None:
        return buffer.read().decode("utf-8", errors="replace")
    return sys.stdin.read()


def block(message: str) -> int:
    emit(sys.stderr, message)
    return 2


def forbid(what: str, solution: str) -> int:
    """Refus total : aucune phrase ne debloque, mais l'agent propose la solution et demande d'etre informe."""
    return block(f"Demande non acceptee - rien n'a ete modifie.\nFORBIDDEN : {what}\n"
                 f"Validation impossible. Solution : {solution}")


def ask_phrase(cli: str, session: str, key: str, what: str, phrase: str) -> int:
    try:
        note_block(cli, session, key)
    except OSError:
        pass  # [DS23] etat non inscriptible : on bloque quand meme
    log(dict(cli=cli, session=session, decision="block", key=key, what=what))
    return block(f"Demande non acceptee - rien n'a ete modifie.\nBLOCKED : {what}\n"
                 f"Pour autoriser, repondre seul sur une ligne : {phrase}")


# ---------------------------------------------------------------- evenements
def on_prompt(cli: str, payload: dict, policy: dict) -> int:
    session = str(payload.get("session_id") or payload.get("conversationId") or "")
    granted = record_prompt(cli, session, payload.get("prompt") or "", policy)
    if granted:
        log(dict(cli=cli, session=session, decision="granted", phrases=granted))
    brief = SCRIPTS / "hook_session_brief.py"
    if brief.exists():
        try:
            result = subprocess.run([sys.executable, str(brief)], input=json.dumps(payload),
                                    capture_output=True, text=True, timeout=10, encoding="utf-8",
                                    errors="replace", env=dict(os.environ, PYTHONIOENCODING="utf-8"))  # [GLM14]
            if result.stdout:
                emit(sys.stdout, result.stdout)
        except (OSError, subprocess.SubprocessError, ValueError):
            pass
    return 0


def normalize(payload: dict) -> tuple[str, str, dict]:
    """(session, nom d'outil, champs) quel que soit le CLI.
    AGY (releve reel 2026-11-29) : conversationId, toolCall = {name, args}, lastUserInput."""
    call = payload.get("toolCall") if isinstance(payload.get("toolCall"), dict) else {}
    session = str(payload.get("session_id") or payload.get("conversationId") or "")
    tool_name = str(payload.get("tool_name") or payload.get("toolName") or call.get("name") or "")
    tool_input = payload.get("tool_input") or payload.get("toolInput") or call.get("args") or {}
    return session, tool_name, tool_input if isinstance(tool_input, dict) else {}


def record_agy_input(cli: str, session: str, text: str, policy: dict) -> None:
    """[DS9] AGY renvoie le meme lastUserInput a chaque appel : un message n'est evalue qu'une fois,
    sinon une phrase tapee AVANT le blocage serait relue APRES et accepterait sans nouvelle reponse."""
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    path = _state_file(cli, session)
    state = _read(path)
    if state.get("last_input") == digest:
        return
    state["last_input"] = digest
    _write(path, state)
    record_prompt(cli, session, text, policy)


def on_pre_tool(cli: str, payload: dict, policy: dict) -> int:
    session, tool_name, tool_input = normalize(payload)
    if payload.get("lastUserInput"):
        record_agy_input(cli, session, str(payload["lastUserInput"]), policy)
    paths, cmds = tool_targets(tool_name, tool_input)

    # Etat des approbations : seules les cibles d'ecriture EXPLICITES comptent, pas le balayage des
    # chemins mentionnes (faux positif du 2026-11-29 sur un simple tail du journal).
    explicit = [p for c in cmds for p in shell_written(c, sweep=False)] + _tool_field_paths(tool_name, tool_input)
    explicit += [m.strip("\"'") for c in cmds if INLINE_SCRIPT_WRITE.search(c) for m in PATH_TOKEN.findall(c)]
    if touches_state(explicit):
        log(dict(cli=cli, session=session, decision="deny", key="state"))
        return forbid("write hook approvals",
                      "donner soi-meme la phrase demandee dans le chat ; l'agent ne l'ecrit jamais.")

    if is_worktree(tool_name, tool_input, cmds) and not is_granted(cli, session, "worktree"):
        event = policy["events"]["worktree"]
        return ask_phrase(cli, session, "worktree", "create a git worktree", event["phrase"])

    if any(GIT_DESTRUCTIVE.search(c) for c in cmds) and not is_granted(cli, session, "git_destructif"):
        event = policy["events"]["git_destructif"]
        return ask_phrase(cli, session, "git_destructif",
                          "destructive git command (clean -f / reset --hard / checkout . / stash drop)", event["phrase"])

    bypass = policy["shell_bypass"]
    if any(p.casefold() in c.casefold() for c in cmds for p in bypass["patterns"]) or \
            any(COMMIT_NOVERIFY.search(c) for c in cmds):
        zone = next(z for z in policy["zones"] if z["id"] == bypass["zone"])
        if not is_granted(cli, session, zone["id"]):
            return ask_phrase(cli, session, zone["id"], f"disable git hooks (zone : {zone['label']})", zone["phrase"])

    if any(ROOT_WIPE.search(c) for c in cmds):
        log(dict(cli=cli, session=session, decision="deny", key="root_wipe"))
        return forbid("wipe repository root (rm -rf . / *)",
                      "si c'est vraiment voulu, le faire manuellement, puis informer l'agent.")

    for raw in paths:
        rel = relative(raw)
        if rel is None or rel == "":
            continue
        zone = zone_of(rel, policy)
        if not zone:
            continue
        if zone["mode"] == "deny":
            log(dict(cli=cli, session=session, decision="deny", key=zone["id"], path=rel))
            return forbid(f"write {rel} (zone : {zone['label']})",
                          "faire la modification dans l'IDE CODESYS, puis informer l'agent.")
        if not is_granted(cli, session, zone["id"]):
            return ask_phrase(cli, session, zone["id"], f"write {rel} (zone : {zone['label']})", zone["phrase"])
    return 0


def _git(*args: str) -> tuple[int, str]:
    try:
        result = subprocess.run(["git", *args], capture_output=True, text=True, cwd=ROOT,
                                timeout=60, encoding="utf-8", errors="replace")
        return result.returncode, (result.stdout + result.stderr).strip()
    except (OSError, subprocess.SubprocessError):
        return 0, ""


def _checks_red() -> list[str]:
    """Controles de fin de lot : G200 (liaison) et fraicheur du bundle. Liste des echecs."""
    problems = []
    for name, args in (("liaison G200 en echec", ["G200_check_linkage.py", "--report"]),
                       ("bundle perime", ["G390_check_bundle_freshness.py", "."])):
        script = SCRIPTS / args[0]
        if not script.exists():
            problems.append(f"script de controle absent : {args[0]}")  # [DS11][GLM3]
            continue
        try:
            result = subprocess.run([sys.executable, str(script), *args[1:]], capture_output=True,
                                    text=True, cwd=ROOT, timeout=120, encoding="utf-8", errors="replace")
        except (OSError, subprocess.SubprocessError):
            continue
        if result.returncode:
            problems.append(name)
    return problems


CODE_PREFIXES = ("code/", "code_xml/")  # [DS26][GLM2]


def _code_dirty() -> bool:
    """[GLM8] porcelaine -z (accents, espaces), fichiers non suivis detailles, casse ignoree."""
    code, out = _git("status", "--porcelain", "-z", "-uall", "--", "CODE", "CODE_XML")
    if code:
        return False
    for entry in out.split("\0"):
        name = entry[3:].casefold() if len(entry) > 3 else ""
        if name.startswith("code_xml/") or (name.startswith("code/") and name.endswith(".st")):
            return True
    return False


def _assistant_text(payload: dict) -> str:
    value = payload.get("last_assistant_message")
    if isinstance(value, list):  # [DS38] blocs de contenu
        value = "\n".join(b.get("text", "") if isinstance(b, dict) else str(b) for b in value)
    text = str(value or "")
    if not text and payload.get("transcript_path"):
        try:
            import hook_stop
            text = hook_stop.last_assistant_text(Path(payload["transcript_path"]))
        except Exception:
            text = ""
    return text


def on_stop(cli: str, payload: dict, policy: dict) -> int:
    session = str(payload.get("session_id") or payload.get("conversationId") or "")
    text = _assistant_text(payload)
    if os.environ.get("HOOK_DEBUG"):
        log(dict(cli=cli, event="stop-debug", keys=sorted(payload), textlen=len(text), tail=text[-60:]))
    if not any(m.casefold() in text.casefold() for m in policy["completion_markers"]):  # [DS32]
        return 0
    if not _code_dirty() or is_granted(cli, session, "fin_lot"):
        return 0
    problems = _checks_red()
    if not problems:
        return 0
    # [DS10][GLM9] stop_hook_active ne suffit plus a passer : on rebloque, borne a 2 relances.
    path = _state_file(cli, session)
    state = _read(path)
    count = int(state.get("fin_lot_blocks", 0))
    if payload.get("stop_hook_active") and count >= 2:
        log(dict(cli=cli, session=session, decision="pass-after-retries", key="fin_lot", problems=problems))
        return 0
    state["fin_lot_blocks"] = count + 1
    _write(path, state)
    event = policy["events"]["fin_lot"]
    return ask_phrase(cli, session, "fin_lot", f"declare lot complete (red checks : {', '.join(problems)})",
                      event["phrase"])


def on_commit_msg(payload_path: str, policy: dict) -> int:
    try:
        message = Path(payload_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return 0
    useful = [l for l in message.splitlines() if l.strip() and not l.lstrip().startswith("#")]  # [DS41]
    first = useful[0].strip() if useful else ""
    body = "\n".join(useful).lower()
    rule = policy["checkpoint_commit"]
    if any(first.lower().startswith(p) for p in rule["prefixes"]) or any(c in body for c in rule["contains"]):
        log(dict(cli="git", decision="checkpoint-pass", subject=first[:120]))  # [GLM18]
        return 0
    code, staged = _git("diff", "--cached", "--name-only")
    if code or not any(l.casefold().startswith(CODE_PREFIXES) for l in staged.splitlines()):
        return 0
    problems = _checks_red()
    event = policy["events"]["commit"]
    if not problems or global_granted("commit", event.get("ttl_minutes", 15), consume=False, phrase=event["phrase"]):
        return 0
    note_global_block("commit")
    log(dict(cli="git", decision="block", key="commit", problems=problems))
    return block(f"Demande non acceptee - commit non cree.\nBLOCKED : commit with red checks "
                 f"({', '.join(problems)})\n"
                 f"Pour autoriser, repondre seul sur une ligne : {event['phrase']} "
                 "(ou commit 'wip(...)' = sauvegarde sans controle)")


def on_pre_push(stdin_text: str, policy: dict) -> int:
    event = policy["events"]["push_force"]
    forced = []
    for line in stdin_text.splitlines():
        parts = line.split()
        if len(parts) != 4:
            continue
        local_sha, remote_sha = parts[1], parts[3]
        if set(local_sha) == {"0"} or set(remote_sha) == {"0"}:  # [DS40] SHA-1 ou SHA-256
            continue
        code, _ = _git("merge-base", "--is-ancestor", remote_sha, local_sha)
        if code != 0:  # [DS24][GLM16] 1 = non ancetre ; autre = invérifiable -> on demande
            forced.append(parts[2])
    if not forced:
        return 0
    if global_granted("push_force", event.get("ttl_minutes", 15), consume=True, phrase=event["phrase"]):
        return 0
    note_global_block("push_force")
    log(dict(cli="git", decision="block", key="push_force", refs=forced))
    return block(f"Demande non acceptee - rien n'a ete pousse.\nBLOCKED : force push on {', '.join(forced)}\n"
                 f"Pour autoriser, repondre seul sur une ligne : {event['phrase']}")


# ---------------------------------------------------------------- main
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cli", required=True, choices=["claude", "codex", "agy", "dsh", "git"])
    parser.add_argument("event", choices=["prompt", "pre-tool", "stop", "commit-msg", "pre-push"])
    parser.add_argument("extra", nargs="*")
    parser.add_argument("--debug", action="store_true", help="journalise chaque appel (diagnostic d'un CLI)")
    args = parser.parse_args(argv)
    if args.debug:
        os.environ["HOOK_DEBUG"] = "1"
    try:
        policy = load_policy()
        if args.event == "commit-msg":
            return on_commit_msg(args.extra[0] if args.extra else "", policy)
        raw = read_stdin()
        if args.event == "pre-push":
            return on_pre_push(raw, policy)
        payload = json.loads(raw) if raw.strip() else {}
        if os.environ.get("HOOK_DEBUG"):
            log(dict(cli=args.cli, event=f"{args.event}-debug", keys=sorted(payload),
                     tool_call=json.dumps(payload.get("toolCall") or payload.get("tool_input"),
                                          ensure_ascii=False)[:600]))
        handler = {"prompt": on_prompt, "pre-tool": on_pre_tool, "stop": on_stop}[args.event]
        return handler(args.cli, payload, policy)
    except Exception as error:  # bug d'outil : on laisse passer, on trace
        log(dict(cli=args.cli, event=args.event, decision="error", error=repr(error)))
        try:
            emit(sys.stderr, f"[hook_entry] erreur interne ignoree : {error!r}")  # [DS21]
        except Exception:
            pass
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
