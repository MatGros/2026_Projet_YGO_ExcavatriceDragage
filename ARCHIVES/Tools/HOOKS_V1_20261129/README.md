# Hooks v1 — archivés le 2026-11-29

Ces scripts ne sont **plus branchés** à aucun CLI. Ils sont remplacés par les **hooks communs** :
source unique `TOOLS/AGENT_WORKFLOW/config/hooks_policy.json` + `TOOLS/AGENT_WORKFLOW/scripts/hook_entry.py`
(Claude, Codex, AGY, DSH, git — voir `AGENTS.md` § 1ter).

Ne jamais les rebrancher : `ARCHIVES/` n'est pas une source active.

## Correspondance ancien → nouveau

- `hook_pre_edit.py` (édition de `CODE/` sans règles lues) → zone `code` de la policy, phrase `VALIDE /CODE`.
- `hook_scope_guard.py` (périmètre de tâche + liste interdite) → zones de la policy (la partie
  « périmètre de tâche Superviseur » n'est pas reprise).
- `hook_worktree_guard.py` (worktree bloqué) → événement `worktree`, phrase `VALIDE WORKTREE`.
- `hook_post_edit.py` (G200 / G340 après chaque édition) → retiré (contrôles en fin de lot et au commit).
- `hook_workflow_attest.py` (attestation de la ligne d'étape, retirée le 2026-11-15) → retiré.

## Encore actifs (non archivés)

- `hook_shell_scope_guard.py` : analyse des commandes shell, appelée par `hook_entry.py`.
- `hook_stop.py` : lecture du dernier message de l'agent, appelée par `hook_entry.py`.
- `hook_session_brief.py` : fiche de démarrage, appelée par `hook_entry.py`.

## Tests archivés

`tests/test_hooks.py` (pre_edit + ancien stop) et `tests/test_scope_guard_hook.py`.
