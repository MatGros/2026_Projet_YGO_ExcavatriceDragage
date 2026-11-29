# Hooks communs — référence unique

> 🎯 Une seule règle de garde pour tous les CLI du projet (Claude Code, Codex, AGY, DSH) et pour git.
> Mis en place le 2026-11-29. Garde **anti-accident**, pas barrière de sécurité (l'agent tourne sous
> le compte de l'exploitant).

---

## 1. Où sont les règles

- **Règles** : [`TOOLS/AGENT_WORKFLOW/config/hooks_policy.json`](../config/hooks_policy.json) — zones protégées,
  phrases, événements. C'est le **seul** fichier à modifier pour changer une règle.
- **Point d'entrée** : [`TOOLS/AGENT_WORKFLOW/scripts/hook_entry.py`](../scripts/hook_entry.py) — lit
  l'événement du CLI, applique les règles, répond au format du CLI.
- **Tests** : `TOOLS/AGENT_WORKFLOW/tests/test_hook_entry.py`.

## 2. Renvois par CLI (aucune règle dedans)

- **Claude Code** : `.claude/settings.json` → `hook_entry.py --cli claude prompt | pre-tool | stop`
- **Codex** : `.codex/hooks.json` → `--cli codex …` (approuver une fois dans Codex : `/hooks`)
- **AGY** : `.agents/plugins/excavatrice-hooks/hooks.json` → `--cli agy pre-tool`
- **DSH** : plugin `TOOLS/AGENT_WORKFLOW/dsh_hooks_plugin/` (événement `tools/pre-execute`), lié aux
  profils DSH web et headless
- **Git** : `TOOLS/AGENT_WORKFLOW/hooks/commit-msg` et `pre-push` (`core.hooksPath`)

## 3. Ce qui est contrôlé

- **Écriture dans une zone** :
  - `CODE/`, `CODE_XML/` → `VALIDE /CODE`
  - skills des agents → `VALIDE /SKILLS`
  - réglages, hooks, gardes, `.git/hooks`, `.git/config` → `VALIDE /HOOKS`
  - `PRJ_CODESYS/` → interdit, aucune phrase
- **Commandes** :
  - contournement des hooks git (`--no-verify`, `-n`, `core.hooksPath`, variables `HOOK_*`) → `VALIDE /HOOKS`
  - git destructif (`clean -f`, `reset --hard`, `checkout .`, `restore .`, `stash drop|clear`) → `VALIDE GIT DESTRUCTIF`
  - worktree → `VALIDE WORKTREE`
  - effacement de la racine du dépôt → interdit
- **Fin de tour** : lot déclaré terminé (« lot terminé », « bundle exporté ») avec `CODE/` modifié et
  liaison G200 rouge ou bundle périmé → `VALIDE FIN LOT`
- **Commit** : commit propre touchant `CODE/` ou `CODE_XML/` avec contrôles rouges → `VALIDE COMMIT`
  (valable 15 min). Un commit `wip(...)` ou contenant `checkpoint` passe toujours.
- **Push forcé** → `VALIDE PUSH FORCE` (usage unique)
- **Lecture** : jamais bloquée.

## 4. La phrase exacte

1. Le hook bloque et affiche :
   ```text
   Demande non acceptee - rien n'a ete modifie.
   BLOCKED : write CODE/A_COMMUN/_TYPES/E_State.st (zone : Code automate)
   Pour autoriser, repondre seul sur une ligne : VALIDE /CODE
   ```
2. L'agent recopie la demande à l'exploitant. **Il n'écrit jamais la phrase lui-même.**
3. L'exploitant répond la phrase, **seule sur une ligne**, **dans la même conversation**.
4. L'action passe ; la zone reste ouverte pour le reste de la conversation.

Règles : une phrase écrite **avant** le blocage ne compte pas ; une phrase ne vaut que pour sa conversation ;
« ok », « oui », « valide /code » ne débloquent rien.

`FORBIDDEN` = aucune phrase possible : le message donne la solution manuelle, l'agent la propose et
demande à être informé une fois faite.

## 5. Diagnostic

- **Journal** : `%LOCALAPPDATA%\ExcavatriceDragage\hooks\decisions.jsonl` (blocages, accords, erreurs).
- **État des accords** : même dossier, un fichier par conversation. Seul l'exploitant les crée, par sa phrase.
- **Trace détaillée d'un CLI** : ajouter `--debug` à la commande du renvoi (journalise chaque appel).
- **Erreur interne du hook** : on laisse passer et on journalise (jamais de blocage sur un bug d'outil).

## 6. Installer / réinstaller (nouveau poste)

Les renvois du dépôt sont versionnés. À refaire sur un nouveau poste :

1. `git config core.hooksPath TOOLS/AGENT_WORKFLOW/hooks`
2. DSH : `dsh plugin --profile web add "link:<depot>/TOOLS/AGENT_WORKFLOW/dsh_hooks_plugin"` (idem `--profile headless`)
3. Codex : `/hooks` dans le projet pour approuver.
4. Redémarrer chaque CLI : les hooks sont lus au démarrage.

## 7. Limites connues

- Écriture faite par un script (Python, outil tiers) : invisible pour tout hook.
- Chemins avec espaces entre guillemets dans le shell : analyse partielle.
- `git --no-verify` tapé par un humain contourne les hooks git.
- AGY : pas de contrôle de fin de lot (événement non confirmé).
- Codex : `ask` non supporté → blocage (exit 2).

## 8. Historique

- Hooks v1 (Claude seul) archivés : `ARCHIVES/Tools/HOOKS_V1_20261129/` (README de correspondance).
- Revues de code DeepSeek + GLM et tests réels (Claude, AGY, DSH, git) : 2026-11-28/29.
