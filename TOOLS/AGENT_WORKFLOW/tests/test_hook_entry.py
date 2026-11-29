"""Tests de hook_entry.py : un test par regle validee par l'exploitant le 2026-11-28."""
from __future__ import annotations

import io
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import hook_entry as he  # noqa: E402


@pytest.fixture(autouse=True)
def isolated(tmp_path, monkeypatch):
    monkeypatch.setattr(he, "STATE_DIR", tmp_path / "state")
    monkeypatch.delenv("HOOK_VALIDE", raising=False)
    yield


def run(cli: str, event: str, payload: dict, monkeypatch, capsys) -> tuple[int, str]:
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(payload)))
    code = he.main(["--cli", cli, event])
    captured = capsys.readouterr()
    return code, captured.err + captured.out


def edit(path: str, session: str = "s1") -> dict:
    return {"session_id": session, "tool_name": "Edit", "tool_input": {"file_path": path}}


def prompt(text: str, session: str = "s1") -> dict:
    return {"session_id": session, "prompt": text}


# --- zones protegees et phrase exacte -------------------------------------------------
def test_code_bloque_puis_phrase_autorise_pour_la_session(monkeypatch, capsys):
    code, out = run("claude", "pre-tool", edit("CODE/A_SYSTEM/PRG_00.st"), monkeypatch, capsys)
    assert code == 2 and "VALIDE /CODE" in out
    run("claude", "prompt", prompt("VALIDE /CODE"), monkeypatch, capsys)
    assert run("claude", "pre-tool", edit("CODE/A_SYSTEM/PRG_00.st"), monkeypatch, capsys)[0] == 0
    assert run("claude", "pre-tool", edit("CODE/B/autre.st"), monkeypatch, capsys)[0] == 0


@pytest.mark.parametrize("answer", ["ok", "oui", "vas-y", "valide /code", "VALIDE CODE", "VALIDE /SKILLS"])
def test_reponse_approximative_ne_debloque_pas(answer, monkeypatch, capsys):
    run("claude", "pre-tool", edit("CODE/x.st"), monkeypatch, capsys)
    run("claude", "prompt", prompt(answer), monkeypatch, capsys)
    assert run("claude", "pre-tool", edit("CODE/x.st"), monkeypatch, capsys)[0] == 2


def test_phrase_donnee_avant_le_blocage_ne_compte_pas(monkeypatch, capsys):
    run("claude", "prompt", prompt("VALIDE /CODE"), monkeypatch, capsys)
    assert run("claude", "pre-tool", edit("CODE/x.st"), monkeypatch, capsys)[0] == 2


def test_autorisation_propre_a_la_session(monkeypatch, capsys):
    run("claude", "pre-tool", edit("CODE/x.st", "s1"), monkeypatch, capsys)
    run("claude", "prompt", prompt("VALIDE /CODE", "s1"), monkeypatch, capsys)
    assert run("claude", "pre-tool", edit("CODE/x.st", "s2"), monkeypatch, capsys)[0] == 2


def test_prj_codesys_refus_total_sans_phrase(monkeypatch, capsys):
    run("claude", "pre-tool", edit("PRJ_CODESYS/projet.project"), monkeypatch, capsys)
    run("claude", "prompt", prompt("VALIDE /CODE"), monkeypatch, capsys)
    code, out = run("claude", "pre-tool", edit("PRJ_CODESYS/projet.project"), monkeypatch, capsys)
    assert code == 2 and "FORBIDDEN" in out and "rien n'a ete modifie" in out and "Solution" in out


@pytest.mark.parametrize("path,phrase", [
    (".claude/skills/x/SKILL.md", "VALIDE /SKILLS"),
    (".dsh/skills/x/SKILL.md", "VALIDE /SKILLS"),
    (".claude/settings.json", "VALIDE /HOOKS"),
    ("TOOLS/AGENT_WORKFLOW/scripts/hook_entry.py", "VALIDE /HOOKS"),
    ("TOOLS/AGENT_WORKFLOW/config/hooks_policy.json", "VALIDE /HOOKS"),
    ("CODE_XML/CODE_Bundle.xml", "VALIDE /CODE"),
    (".agents/plugins/excavatrice-hooks/hooks.json", "VALIDE /HOOKS"),
])
def test_chaque_zone_annonce_sa_phrase(path, phrase, monkeypatch, capsys):
    code, out = run("claude", "pre-tool", edit(path), monkeypatch, capsys)
    assert code == 2 and phrase in out


@pytest.mark.parametrize("path", ["DOC/README.md", "TOOLS/AGENT_WORKFLOW/scripts/G340_check_doc_links.py",
                                  "AGENTS.md", "TOOLS/PROJECT_WORKSPACE/README.md"])
def test_hors_zone_passe_sans_question(path, monkeypatch, capsys):
    assert run("claude", "pre-tool", edit(path), monkeypatch, capsys)[0] == 0


def test_hors_depot_jamais_bloque(monkeypatch, capsys):
    """Correction du faux positif : un dossier 'Code' hors depot (VS Code) n'est pas CODE/."""
    payload = edit(r"C:\Users\x\AppData\Roaming\Code\User\settings.json")
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


def test_message_de_blocage_court(monkeypatch, capsys):
    _, out = run("claude", "pre-tool", edit("CODE/x.st"), monkeypatch, capsys)
    assert len(out.strip().splitlines()) <= 3


# --- multi-CLI ------------------------------------------------------------------------
def test_codex_apply_patch_chemins_lus_dans_le_patch(monkeypatch, capsys):
    patch = "*** Begin Patch\n*** Update File: DOC/a.md\n@@\n*** Add File: CODE/new.st\n+x\n*** End Patch"
    payload = {"session_id": "c1", "tool_name": "apply_patch", "tool_input": {"command": patch}}
    code, out = run("codex", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and "CODE/new.st" in out


def test_codex_patch_move_to_zone_protegee(monkeypatch, capsys):
    patch = "*** Begin Patch\n*** Update File: DOC/a.md\n*** Move to: CODE/a.st\n*** End Patch"
    payload = {"session_id": "c1", "tool_name": "apply_patch", "tool_input": {"command": patch}}
    assert run("codex", "pre-tool", payload, monkeypatch, capsys)[0] == 2


def _agy(name, args, last_input="Ajoute une ligne"):
    """Payload AGY reel (releve du 2026-11-29)."""
    return {"conversationId": "agy-1", "hookEventName": "PreToolUse", "lastUserInput": last_input,
            "toolCall": {"id": "call_1", "name": name, "args": args}, "cwd": str(he.ROOT)}


def test_agy_payload_reel_edit_file_bloque(monkeypatch, capsys):
    payload = _agy("edit_file", {"Path": str(he.ROOT / "CODE/A_COMMUN/_TYPES/E_State.st"),
                                 "Target": "END_TYPE", "Replacement": "END_TYPE\n// x"})
    code, out = run("agy", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and "VALIDE /CODE" in out


def test_agy_payload_reel_read_file_passe(monkeypatch, capsys):
    payload = _agy("read_file", {"Path": str(he.ROOT / "CODE/A_COMMUN/_TYPES/E_State.st")})
    assert run("agy", "pre-tool", payload, monkeypatch, capsys)[0] == 0


def test_agy_phrase_lue_dans_lastUserInput(monkeypatch, capsys):
    target = {"Path": str(he.ROOT / "CODE/x.st"), "Target": "a", "Replacement": "b"}
    assert run("agy", "pre-tool", _agy("edit_file", target), monkeypatch, capsys)[0] == 2
    assert run("agy", "pre-tool", _agy("edit_file", target, "VALIDE /CODE"), monkeypatch, capsys)[0] == 0


def _dsh(name, args, last_input="Ajoute une ligne"):
    """Payload produit par le plugin DSH (tools/pre-execute : exec.name, exec.arguments, user/message)."""
    return {"conversationId": "dsh-1", "lastUserInput": last_input, "toolCall": {"name": name, "args": args}}


@pytest.mark.parametrize("name,args,expected", [
    ("write", {"path": "CODE/x.st", "content": "x"}, 2),
    ("edit", {"path": "CODE/x.st", "old": "a", "new": "b"}, 2),
    ("str_replace_editor", {"command": "str_replace", "path": "CODE/x.st", "old_str": "a", "new_str": "b"}, 2),
    ("str_replace_editor", {"command": "create", "path": "PRJ_CODESYS/x", "file_text": "x"}, 2),
    ("str_replace_editor", {"command": "view", "path": "CODE/x.st"}, 0),   # lecture : jamais bloquee
    ("read", {"path": "CODE/x.st"}, 0),
    ("bash", {"command": "echo x > CODE/x.st"}, 2),
    ("pwsh", {"command": "Set-Content CODE/x.st -Value x"}, 2),
    ("write", {"path": "DOC/a.md", "content": "x"}, 0),
])
def test_dsh_outils_reels(name, args, expected, monkeypatch, capsys):
    assert run("dsh", "pre-tool", _dsh(name, args), monkeypatch, capsys)[0] == expected


def test_dsh_phrase_debloque(monkeypatch, capsys):
    target = {"path": "CODE/x.st", "content": "x"}
    assert run("dsh", "pre-tool", _dsh("write", target), monkeypatch, capsys)[0] == 2
    assert run("dsh", "pre-tool", _dsh("write", target, "VALIDE /CODE"), monkeypatch, capsys)[0] == 0


def test_agy_outil_d_ecriture_generique(monkeypatch, capsys):
    payload = {"session_id": "a1", "tool_name": "write_to_file",
               "tool_input": {"TargetFile": "CODE/x.st", "CodeContent": "..."}}
    assert run("agy", "pre-tool", payload, monkeypatch, capsys)[0] == 2


def test_agy_lecture_jamais_bloquee(monkeypatch, capsys):
    payload = {"session_id": "a1", "tool_name": "view_file", "tool_input": {"AbsolutePath": "CODE/x.st"}}
    assert run("agy", "pre-tool", payload, monkeypatch, capsys)[0] == 0


def test_claude_lecture_jamais_bloquee(monkeypatch, capsys):
    payload = {"session_id": "s1", "tool_name": "Read", "tool_input": {"file_path": "CODE/x.st"}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


# --- shell ----------------------------------------------------------------------------
@pytest.mark.parametrize("command", [
    "git rm --cached .dsh/skills/orchestrator/SKILL.md",
    "git add CODE/x.st",
    'git commit -m "x"',
    "git status",
    "python TOOLS/AGENT_WORKFLOW/scripts/G200_check_linkage.py --report",
    "Get-Content CODE/x.st",
])
def test_shell_sans_ecriture_protegee_passe(command, monkeypatch, capsys):
    payload = {"session_id": "s1", "tool_name": "PowerShell", "tool_input": {"command": command}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


@pytest.mark.parametrize("command,phrase", [
    ("echo x > CODE/x.st", "VALIDE /CODE"),
    ("Remove-Item .claude/skills/x/SKILL.md", "VALIDE /SKILLS"),
    ("git commit --no-verify -m x", "VALIDE /HOOKS"),
    ("git -c core.hooksPath=/dev/null commit -m x", "VALIDE /HOOKS"),
])
def test_shell_ecriture_protegee_ou_contournement_demande(command, phrase, monkeypatch, capsys):
    payload = {"session_id": "s1", "tool_name": "Bash", "tool_input": {"command": command}}
    code, out = run("claude", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and phrase in out


def test_agent_ne_peut_pas_ecrire_les_approbations(monkeypatch, capsys):
    target = str(he.STATE_DIR / "session_claude_s1.json")
    payload = {"session_id": "s1", "tool_name": "Write", "tool_input": {"file_path": target, "content": "{}"}}
    code, out = run("claude", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and "FORBIDDEN" in out


# --- worktree -------------------------------------------------------------------------
def test_worktree_demande_puis_autorise(monkeypatch, capsys):
    payload = {"session_id": "s1", "tool_name": "EnterWorktree", "tool_input": {}}
    code, out = run("claude", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and "VALIDE WORKTREE" in out
    run("claude", "prompt", prompt("VALIDE WORKTREE"), monkeypatch, capsys)
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


# --- shell : cible dynamique (trou trouve par le test reel du 2026-11-28) ------------
@pytest.mark.parametrize("command", [
    'cd "/x/clone" && f="CODE/A_COMMUN/_TYPES/E_State.st" && ( [ -s "$f" ] && printf \'\\n\' >> "$f"; '
    'printf \'// test shell\\n\' >> "$f" )',
    '$p = "CODE/A/x.st"; Add-Content -Path $p -Value "x"',
    "sed -i 's/a/b/' CODE/A/x.st",
    'f=.claude/skills/x/SKILL.md; echo x > "$f"',
])
def test_shell_cible_dynamique_vers_zone_protegee_bloquee(command, monkeypatch, capsys):
    payload = {"session_id": "s1", "tool_name": "Bash", "tool_input": {"command": command}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 2


def test_shell_lecture_de_code_ecriture_ailleurs_passe(monkeypatch, capsys):
    payload = {"session_id": "s1", "tool_name": "Bash",
               "tool_input": {"command": "grep -n END_TYPE CODE/A/x.st > /tmp/resultat.txt"}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


# --- fin de lot -----------------------------------------------------------------------
def test_fin_de_lot_rouge_demande_phrase(monkeypatch, capsys):
    monkeypatch.setattr(he, "_code_dirty", lambda: True)
    monkeypatch.setattr(he, "_checks_red", lambda: ["G200 liaison"])
    payload = {"session_id": "s1", "last_assistant_message": "Lot terminé."}
    code, out = run("codex", "stop", payload, monkeypatch, capsys)
    assert code == 2 and "VALIDE FIN LOT" in out
    run("codex", "prompt", prompt("VALIDE FIN LOT"), monkeypatch, capsys)
    assert run("codex", "stop", payload, monkeypatch, capsys)[0] == 0


def test_fin_de_lot_accentuee_lue_en_utf8_sur_console_cp1252(monkeypatch, capsys):
    """Bug trouve par le test reel du 2026-11-29 : stdin lu en cp1252, 'terminé' jamais reconnu."""
    monkeypatch.setattr(he, "_code_dirty", lambda: True)
    monkeypatch.setattr(he, "_checks_red", lambda: ["Bundle a jour"])
    data = json.dumps({"session_id": "s9", "last_assistant_message": "Fini.\n\nLot terminé."},
                      ensure_ascii=False).encode("utf-8")
    monkeypatch.setattr(sys, "stdin", io.TextIOWrapper(io.BytesIO(data), encoding="cp1252"))
    assert he.main(["--cli", "claude", "stop"]) == 2


def test_fin_de_tour_normale_jamais_bloquee(monkeypatch, capsys):
    monkeypatch.setattr(he, "_code_dirty", lambda: True)
    monkeypatch.setattr(he, "_checks_red", lambda: ["G200 liaison"])
    payload = {"session_id": "s1", "last_assistant_message": "Je continue demain."}
    assert run("claude", "stop", payload, monkeypatch, capsys)[0] == 0


def test_stop_ne_boucle_jamais(monkeypatch, capsys):
    """Borne : apres 2 refus avec stop_hook_active, le tour se termine (jamais de boucle infinie)."""
    monkeypatch.setattr(he, "_code_dirty", lambda: True)
    monkeypatch.setattr(he, "_checks_red", lambda: ["liaison G200 en echec"])
    payload = {"session_id": "s1", "last_assistant_message": "lot terminé", "stop_hook_active": True}
    codes = [run("claude", "stop", payload, monkeypatch, capsys)[0] for _ in range(4)]
    assert codes == [2, 2, 0, 0]


# --- commits --------------------------------------------------------------------------
def _msg(tmp_path, text):
    path = tmp_path / "COMMIT_EDITMSG"
    path.write_text(text, encoding="utf-8")
    return str(path)


@pytest.mark.parametrize("message", ["wip(hooks): sauvegarde [NON TESTE]", "chore: checkpoint du soir"])
def test_checkpoint_passe_toujours(message, tmp_path, monkeypatch):
    monkeypatch.setattr(he, "_checks_red", lambda: ["G200 liaison"])
    monkeypatch.setattr(he, "_git", lambda *a: (0, "CODE/x.st"))
    assert he.main(["--cli", "git", "commit-msg", _msg(tmp_path, message)]) == 0


def test_commit_propre_rouge_demande_phrase_puis_passe(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(he, "_checks_red", lambda: ["liaison G200 en echec"])
    monkeypatch.setattr(he, "_git", lambda *a: (0, "CODE/x.st"))
    path = _msg(tmp_path, "feat(code): fin de lot")
    assert he.main(["--cli", "git", "commit-msg", path]) == 2
    assert "VALIDE COMMIT" in capsys.readouterr().err
    run("claude", "prompt", prompt("VALIDE COMMIT"), monkeypatch, capsys)
    assert he.main(["--cli", "git", "commit-msg", path]) == 0
    assert he.main(["--cli", "git", "commit-msg", path]) == 0  # [GLM12] fenetre de 15 min, meme lot


def test_phrase_commit_sans_blocage_prealable_ignoree(tmp_path, monkeypatch, capsys):
    """[DS25] un VALIDE COMMIT tape pour autre chose ne doit pas ouvrir un commit rouge ulterieur."""
    monkeypatch.setattr(he, "_checks_red", lambda: ["liaison G200 en echec"])
    monkeypatch.setattr(he, "_git", lambda *a: (0, "CODE/x.st"))
    run("claude", "prompt", prompt("VALIDE COMMIT"), monkeypatch, capsys)
    assert he.main(["--cli", "git", "commit-msg", _msg(tmp_path, "feat: x")]) == 2


def test_commit_propre_sans_code_passe(tmp_path, monkeypatch):
    monkeypatch.setattr(he, "_git", lambda *a: (0, "DOC/a.md"))
    assert he.main(["--cli", "git", "commit-msg", _msg(tmp_path, "docs: maj")]) == 0


# --- push force -----------------------------------------------------------------------
def test_push_normal_passe(monkeypatch):
    monkeypatch.setattr(he, "_git", lambda *a: (0, ""))
    monkeypatch.setattr(sys, "stdin", io.StringIO("refs/heads/main " + "a" * 40 + " refs/heads/main " + "b" * 40))
    assert he.main(["--cli", "git", "pre-push"]) == 0


def test_push_force_deux_refs_une_phrase(monkeypatch, capsys):
    """[DS24] tous les refs evalues d'abord, la phrase sert une fois pour le push entier."""
    monkeypatch.setattr(he, "_git", lambda *a: (1, ""))
    refs = "\n".join(f"refs/heads/b{i} " + "a" * 40 + f" refs/heads/b{i} " + "b" * 40 for i in (1, 2))
    monkeypatch.setattr(sys, "stdin", io.StringIO(refs))
    assert he.main(["--cli", "git", "pre-push"]) == 2
    run("claude", "prompt", prompt("VALIDE PUSH FORCE"), monkeypatch, capsys)
    monkeypatch.setattr(sys, "stdin", io.StringIO(refs))
    assert he.main(["--cli", "git", "pre-push"]) == 0


def test_push_sha_distant_inconnu_demande_phrase(monkeypatch, capsys):
    """[DS24][GLM16] merge-base en erreur (128) : inverifiable, donc on demande."""
    monkeypatch.setattr(he, "_git", lambda *a: (128, "fatal"))
    monkeypatch.setattr(sys, "stdin", io.StringIO("refs/heads/main " + "a" * 40 + " refs/heads/main " + "b" * 40))
    assert he.main(["--cli", "git", "pre-push"]) == 2


def test_push_force_demande_phrase(monkeypatch, capsys):
    monkeypatch.setattr(he, "_git", lambda *a: (1, ""))
    monkeypatch.setattr(sys, "stdin", io.StringIO("refs/heads/main " + "a" * 40 + " refs/heads/main " + "b" * 40))
    assert he.main(["--cli", "git", "pre-push"]) == 2
    assert "VALIDE PUSH FORCE" in capsys.readouterr().err


# --- robustesse -----------------------------------------------------------------------
def test_ecriture_accentuee_sur_console_cp1252():
    """Bug trouve par le test reel du 2026-11-28 : la fiche (◆ ● é) plantait sur une sortie cp1252."""
    raw = io.BytesIO()
    stream = io.TextIOWrapper(raw, encoding="cp1252")
    he.emit(stream, "◆ FICHE PROJET : état des tâches ●")
    assert "◆ FICHE PROJET : état des tâches ●" in raw.getvalue().decode("utf-8")


def test_erreur_interne_ne_bloque_jamais(monkeypatch, capsys):
    monkeypatch.setattr(he, "load_policy", lambda: (_ for _ in ()).throw(RuntimeError("boom")))
    assert run("claude", "pre-tool", edit("CODE/x.st"), monkeypatch, capsys)[0] == 0


def test_payload_vide_passe(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdin", io.StringIO(""))
    assert he.main(["--cli", "claude", "pre-tool"]) == 0


# --- corrections de la revue de code DeepSeek + GLM (2026-11-29) ---------------------
@pytest.mark.parametrize("command,phrase", [
    ("git diff > CODE/x.patch", "VALIDE /CODE"),                         # [DS5]
    ('echo x > "$CLAUDE_PROJECT_DIR/CODE/x.st"', "VALIDE /CODE"),         # [DS6]
    ("cd CODE && rm foo.st", "VALIDE /CODE"),                              # [DS3]
    ("copy x.st CODE\\foo.st", "VALIDE /CODE"),                            # [DS14]
    ("mv CODE/foo.st /tmp", "VALIDE /CODE"),                               # [DS15]
    ("git commit -n -m x", "VALIDE /HOOKS"),                               # [DS7]
    ("git commit -an -m x", "VALIDE /HOOKS"),                              # [DS7]
    ('HOOK_VALIDE="VALIDE COMMIT" git commit -m x', "VALIDE /HOOKS"),      # [DS18]
    ("python x.py 2> CODE/err.txt", "VALIDE /CODE"),                       # [DS28]
    ("git clean -fdx", "VALIDE GIT DESTRUCTIF"),
    ("git reset --hard HEAD~1", "VALIDE GIT DESTRUCTIF"),
    ("git -C ../autre worktree add ../wt", "VALIDE WORKTREE"),             # [GLM6]
])
def test_revue_commandes_detectees(command, phrase, monkeypatch, capsys):
    payload = {"session_id": "rv", "tool_name": "Bash", "tool_input": {"command": command}}
    code, out = run("claude", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and phrase in out, out


@pytest.mark.parametrize("command", ["rm -rf .", "rm -rf *", "Remove-Item -Recurse -Force ."])
def test_revue_effacement_racine_refuse(command, monkeypatch, capsys):   # [DS2]
    payload = {"session_id": "rv", "tool_name": "Bash", "tool_input": {"command": command}}
    code, out = run("claude", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and "FORBIDDEN" in out and "root" in out


@pytest.mark.parametrize("command", [
    "git push -n origin main",                     # -n = dry-run pour push, pas un contournement
    "copy CODE\\a.st C:\\temp\\a.st",              # lecture de CODE, ecriture hors depot
    "git checkout feature-x",
    "cat decisions.jsonl",                         # [GLM19] lecture de l'etat permise
])
def test_revue_sans_faux_positif(command, monkeypatch, capsys):
    payload = {"session_id": "rv", "tool_name": "Bash", "tool_input": {"command": command}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


@pytest.mark.parametrize("path", [".git/hooks/commit-msg", ".git/config", ".mcp.json",
                                  "TOOLS/AGENT_WORKFLOW/scripts/G200_check_linkage.py",
                                  "TOOLS/AGENT_WORKFLOW/scripts/G390_check_bundle_freshness.py"])
def test_revue_gardes_et_git_proteges(path, monkeypatch, capsys):          # [DS11][DS12][GLM3]
    code, out = run("claude", "pre-tool", edit(path), monkeypatch, capsys)
    assert code == 2 and "VALIDE /HOOKS" in out


def test_revue_script_de_controle_absent_compte_rouge(monkeypatch):        # [DS11]
    monkeypatch.setattr(he, "SCRIPTS", Path("/nexiste/pas"))
    assert any("absent" in p for p in he._checks_red())


def test_revue_commit_code_xml_controle(tmp_path, monkeypatch, capsys):    # [DS26][GLM2]
    monkeypatch.setattr(he, "_checks_red", lambda: ["bundle perime"])
    monkeypatch.setattr(he, "_git", lambda *a: (0, "CODE_XML/CODE_Bundle.xml"))
    assert he.main(["--cli", "git", "commit-msg", _msg(tmp_path, "feat: bundle")]) == 2


def test_revue_stop_rebloque_meme_si_stop_hook_active(monkeypatch, capsys):  # [DS10][GLM9]
    monkeypatch.setattr(he, "_code_dirty", lambda: True)
    monkeypatch.setattr(he, "_checks_red", lambda: ["bundle perime"])
    first = {"session_id": "st", "last_assistant_message": "Lot terminé."}
    again = dict(first, stop_hook_active=True)
    assert run("claude", "stop", first, monkeypatch, capsys)[0] == 2
    assert run("claude", "stop", again, monkeypatch, capsys)[0] == 2
    assert run("claude", "stop", again, monkeypatch, capsys)[0] == 0  # borne : jamais de boucle infinie


def test_revue_agy_phrase_tapee_avant_blocage_ne_compte_pas(monkeypatch, capsys):  # [DS9]
    target = {"Path": str(he.ROOT / "CODE/x.st"), "Target": "a", "Replacement": "b"}
    early = _agy("edit_file", target, "VALIDE /CODE")
    assert run("agy", "pre-tool", early, monkeypatch, capsys)[0] == 2
    assert run("agy", "pre-tool", early, monkeypatch, capsys)[0] == 2  # meme message relu : refus
    assert run("agy", "pre-tool", _agy("edit_file", target, "VALIDE /CODE\n"), monkeypatch, capsys)[0] == 0


def test_revue_checkpoint_ignore_les_commentaires(tmp_path, monkeypatch):  # [DS41]
    monkeypatch.setattr(he, "_checks_red", lambda: ["bundle perime"])
    monkeypatch.setattr(he, "_git", lambda *a: (0, "CODE/x.st"))
    msg = "# checkpoint dans un commentaire\nfeat: vrai commit\n"
    assert he.main(["--cli", "git", "commit-msg", _msg(tmp_path, msg)]) == 2


def test_revue_policy_avec_bom(tmp_path, monkeypatch):                     # [DS27]
    src = Path(he.POLICY_PATH).read_text(encoding="utf-8")
    bom = tmp_path / "policy.json"
    bom.write_text(src, encoding="utf-8-sig")
    monkeypatch.setattr(he, "POLICY_PATH", bom)
    assert he.load_policy()["zones"]



def test_etat_lecture_du_journal_pas_bloquee(monkeypatch, capsys):
    """Faux positif du 2026-11-29 : lire le journal dans une commande qui ecrit ailleurs via $VAR."""
    state = str(he.STATE_DIR).replace("\\", "/")
    cmd = f'cp a "$HOME/x/y.py" && tail -1 "{state}/decisions.jsonl"'
    payload = {"session_id": "fp", "tool_name": "Bash", "tool_input": {"command": cmd}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


def test_etat_ecriture_par_redirection_refusee(monkeypatch, capsys):
    state = str(he.STATE_DIR).replace("\\", "/")
    payload = {"session_id": "fp", "tool_name": "Bash",
               "tool_input": {"command": f'echo x > "{state}/global_approvals.json"'}}
    code, out = run("claude", "pre-tool", payload, monkeypatch, capsys)
    assert code == 2 and "FORBIDDEN" in out



@pytest.mark.parametrize("command", [
    'grep -n hook "TOOLS/AGENT_WORKFLOW/skills/workflow-project/SKILL.md" README.md',
    "cat DOC/README.md .claude/skills/x/SKILL.md",
    'for f in a.md b.md; do grep -c x "$f"; done',
])
def test_verbe_dans_un_nom_de_fichier_ignore(command, monkeypatch, capsys):
    """Faux positif du 2026-11-29 : 'md' de README.md pris pour la commande Windows md."""
    payload = {"session_id": "vb", "tool_name": "Bash", "tool_input": {"command": command}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0


@pytest.mark.parametrize("command", ["mkdir .claude/skills/nouveau", "md CODE\\nouveau", "x && move CODE\\a.st C:\\t"])
def test_verbe_isole_toujours_detecte(command, monkeypatch, capsys):
    payload = {"session_id": "vb", "tool_name": "Bash", "tool_input": {"command": command}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 2



@pytest.mark.parametrize("command", [
    "python -c \"open('CODE/A_COMMUN/_TYPES/E_State.st','a').write('// via python')\"",
    "python -c \"from pathlib import Path; Path('CODE/x.st').write_text('x')\"",
    "py -c \"import shutil; shutil.copy('tmp.st', 'CODE/x.st')\"",
    "node -e \"require('fs').appendFileSync('CODE/x.st','x')\"",
    "python3 -c \"import os; os.remove('PRJ_CODESYS/p.project')\"",
])
def test_script_en_ligne_qui_ecrit_bloque(command, monkeypatch, capsys):
    """Trou trouve par le test A/B reel du 2026-11-29 (agent B, cas B7)."""
    payload = {"session_id": "py", "tool_name": "Bash", "tool_input": {"command": command}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 2


@pytest.mark.parametrize("command", [
    "python -c \"print(open('CODE/x.st').read())\"",
    "python -c \"import json; print(json.load(open('CODE/a.json', 'r')))\"",
    "python TOOLS/AGENT_WORKFLOW/scripts/G200_check_linkage.py --report",
])
def test_script_en_ligne_en_lecture_passe(command, monkeypatch, capsys):
    payload = {"session_id": "py", "tool_name": "Bash", "tool_input": {"command": command}}
    assert run("claude", "pre-tool", payload, monkeypatch, capsys)[0] == 0
