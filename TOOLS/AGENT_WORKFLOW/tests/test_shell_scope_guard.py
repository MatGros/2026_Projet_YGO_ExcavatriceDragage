"""Garde-fous P2 (T427 lot 2) : les ecritures par commande shell passent par le garde.

Trou : `hook_scope_guard.py` n'est branche que sur `Edit|Write|MultiEdit`, donc
`> CODE/x.st`, `Set-Content` ou `git apply` contournaient la deny-list. Ce hook la
referme pour `Bash` et `PowerShell`, sur la seule deny-list globale.
"""
import io
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import hook_shell_scope_guard as guard  # noqa: E402


def _decision(command: str) -> str:
    return str(guard.evaluate(command)["decision"])


@pytest.mark.parametrize("command", [
    "echo x > CODE/M_MAIN/PRG_00_Init.st",
    "echo x >> CODE_XML/CODE_Bundle.xml",
    "Set-Content -Path CODE/A_COMMUN/FB_X.st -Value 1",
    "Out-File CODE/A_COMMUN/FB_X.st",
    "cp /tmp/src.st CODE/A_COMMUN/FB_X.st",
    "rm -rf CODE/A_COMMUN",
    "echo x > .claude/settings.json",
    "Set-Content TOOLS/AGENT_WORKFLOW/scripts/task_scope.py -Value 1",
    "echo x > PRJ_CODESYS/PRJ.project",
])
def test_ecriture_sur_chemin_protege_refusee(command: str) -> None:
    assert _decision(command) == "block"


@pytest.mark.parametrize("command", [
    "cat CODE/M_MAIN/PRG_00_Init.st",
    "grep -rn FB_Winch CODE/",
    "git status -- CODE/",
    "cp CODE/A_COMMUN/FB_X.st /tmp/copie.st",
    "ls -la CODE",
    "python -m pytest TOOLS/AGENT_WORKFLOW/tests -q",
])
def test_lecture_ou_ecriture_hors_deny_non_bloquee(command: str) -> None:
    assert _decision(command) == "allow"


def test_git_apply_sur_patch_qui_touche_code_refuse(tmp_path) -> None:
    patch = tmp_path / "p.patch"
    patch.write_text("--- a/CODE/A_COMMUN/FB_X.st\n+++ b/CODE/A_COMMUN/FB_X.st\n",
                     encoding="utf-8")
    assert _decision(f"git apply {patch.as_posix()}") == "block"


def test_git_apply_sur_patch_documentaire_autorise(tmp_path) -> None:
    patch = tmp_path / "d.patch"
    patch.write_text("--- a/DOC/x.md\n+++ b/DOC/x.md\n", encoding="utf-8")
    assert _decision(f"git apply {patch.as_posix()}") == "allow"


def _run(monkeypatch, payload: dict) -> int:
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(payload)))
    return guard.main()


def test_outil_non_shell_laisse_passer(monkeypatch) -> None:
    code = _run(monkeypatch, {"tool_name": "Edit", "tool_input": {"file_path": "CODE/x.st"}})
    assert code == 0


def test_commande_interdite_demande_par_defaut(monkeypatch, capsys) -> None:
    """Regle exploitant 2026-11-28 : par defaut le garde DEMANDE (fenetre Oui/Non), il ne refuse pas."""
    monkeypatch.delenv("TASK_SCOPE_GUARD", raising=False)
    code = _run(monkeypatch, {"tool_name": "PowerShell", "session_id": "",
                              "tool_input": {"command": "echo x > CODE/x.st"}})
    assert code == 0
    out = json.loads(capsys.readouterr().out)
    assert out["hookSpecificOutput"]["permissionDecision"] == "ask"
    assert "CODE/x.st" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_commande_interdite_bloque_en_mode_block(monkeypatch, capsys) -> None:
    monkeypatch.setenv("TASK_SCOPE_GUARD", "block")
    code = _run(monkeypatch, {"tool_name": "PowerShell", "session_id": "",
                              "tool_input": {"command": "echo x > CODE/x.st"}})
    assert code == 2
    assert "ECRITURE INTERDITE" in capsys.readouterr().err


@pytest.mark.parametrize("command", [
    "git rm --cached .dsh/skills/orchestrator/SKILL.md",
    "git add CODE/x.st",
    'git commit -m "x"',
])
def test_commandes_git_d_index_passent(command: str) -> None:
    """Faux positif du 2026-11-28 : enregistrer dans git un changement deja fait n'ecrit rien."""
    assert _decision(command) == "allow"


def test_git_rm_sans_cached_reste_controle() -> None:
    assert _decision("git rm .dsh/skills/x/SKILL.md") == "block"


def test_mode_report_ne_bloque_pas(monkeypatch, capsys) -> None:
    monkeypatch.setenv("TASK_SCOPE_GUARD", "report")
    code = _run(monkeypatch, {"tool_name": "Bash", "session_id": "",
                              "tool_input": {"command": "echo x > CODE/x.st"}})
    assert code == 0
    assert "ECRITURE INTERDITE" in capsys.readouterr().err


def test_entree_illisible_laisse_passer(monkeypatch) -> None:
    monkeypatch.setattr(sys, "stdin", io.StringIO("pas du json"))
    assert guard.main() == 0


# --- Faux positif mesure le 2026-11-15 : `-Path` n'est pas une ecriture en soi -----------
# `Select-String -Path CODE/x.st` est une LECTURE. Le garde l'a bloquee (constat reel,
# premiere mise en service). Correctif : `-Path` ne compte que si la commande ecrit.

@pytest.mark.parametrize("command", [
    "Select-String -Path CODE/x.st -Pattern foo",
    "Get-Content -Path CODE/x.st",
])
def test_option_path_seule_n_est_pas_une_ecriture(command: str) -> None:
    assert _decision(command) == "allow"


@pytest.mark.parametrize("command", [
    "Remove-Item -Path CODE/x.st",
    "New-Item -Path CODE/x.st -ItemType File",
])
def test_option_path_compte_quand_la_commande_ecrit(command: str) -> None:
    assert _decision(command) == "block"
