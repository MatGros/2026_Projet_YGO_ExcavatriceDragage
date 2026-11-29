# T427 — Point relais : pilotage multi-PC et orchestrateur unique

Date : 2026-11-29 · Version : v0.1 · Destiné : coordinateur T427 (reprise sur un autre poste)

## 1. Demande de l'exploitant (à intégrer au cadrage T427)

- Un **orchestrateur général** unique par projet : il porte les tâches principales et la vision d'ensemble.
- Des **coordinateurs** par tâche ou sous-tâche, responsables de leur périmètre.
- Au lancement d'un projet, les agents reprennent le contexte de la veille **sans recréer les terminaux à la main**.
- Le suivi doit être le **même sur tous les PC** (Git), pas dans une session de chat ni dans la mémoire locale d'un poste.
- La solution doit utiliser les **abonnements déjà en place** (VS Code, Claude Code, Codex, Ollama), sans nouveau service payant.

Statut : demande **ajoutée à l'objectif de T427** par décision de l'exploitant. `TASKS.yaml` n'a pas été modifié par cette session (verrou CC01 respecté). L'intégration dans le catalogue reste au coordinateur.

## 2. Constats de la session du 2026-11-29

- Tâche T0 (hooks communs) : **non réouverte**. La réouverture passe par le coordinateur, pas par un agent.
- Le « Terminal Manager » désactivé est `fabiospampinato.vscode-terminals` (Terminals Manager). Terminal Keeper le remplace.
- Les dossiers et fichiers des terminaux Terminal Keeper restent des réglages locaux à chaque poste, sauf `.vscode/sessions.json`, versionné.
- L'historique des sessions Claude Code et la mémoire de l'agent restent **locaux** à chaque poste (hors dépôt). Un autre PC ne les voit pas. Ce qui doit survivre doit être dans `DOC/`.

## 3. Ce qui a été fait

| Élément | État | Preuve |
|---|---|---|
| Lanceur unique des serveurs (mprocs 0.9.6, installé via scoop) | Fait, test partiel | Test à 2 flux, redémarrage unitaire et arrêt propre validés |
| `TOOLS/PROJECT_WORKSPACE/serveurs/mprocs.yaml` | Fait | 4 lanceurs `.bat` ou commandes + processus Statut |
| `TOOLS/PROJECT_WORKSPACE/serveurs/statut_serveurs.ps1` | Fait, sortie vérifiée | Deux lignes par serveur, couleurs, DSH suivi via Ollama (port 11434) |
| `.vscode/sessions.json` : `Server (groupe)` | Fait | Lance mprocs ; `Server` inchangée |
| Warnings Codex : BOM retiré de `SKILL.md` | Fait | Octets `2d 2d 2d` après correction |
| Warnings Codex : `memory_tool` supprimé, `project_doc_max_bytes = 40000` | Fait dans `~/.codex/config.toml` (hors dépôt) | Sauvegarde `config.toml.bak_20261129` |
| Commit de sauvegarde | `74049820` (wip, non testé) | 4 fichiers de ce travail |

## 4. Points ouverts

1. **Test réel du bandeau Statut et des couleurs** dans mprocs (non vérifié à l'écran).
2. **Ouverture de l'URL dans le navigateur par défaut** : fonction non vérifiée dans mprocs.
3. **Ligne de vie des serveurs** (ex. superviseur actif, messages lus) : point d'accès du superviseur à identifier.
4. **Règle d'usage** : ne jamais lancer `Server` et `Server (groupe)` en même temps (conflit sur 8081, 8082, 20128).
5. **Fichiers non committés** hors de ce travail :
   - `.vscode/settings.json` : modifié par un autre agent ou par l'exploitant (exclusions de recherche, auto-découverte des tests Python). À décider.
   - `.dsh_tmp/` : dossier temporaire, suppression manuelle.
   - `DOC/WFLOW/MISE_EN_SERVICE/DOSSIER_CHALLENGE_HOOKS_20261123_v0.1.md` : non suivi, origine à confirmer.
6. **Codex** : approuver les hooks avec `/hooks`, puis redémarrer. Vérifier que les 3 warnings ont disparu.
7. **AGENTS.md** : 36 Ko, Codex en lisait 32 Ko. Le réglage `project_doc_max_bytes` est une solution temporaire. La réduction du fichier reste une décision à prendre.
8. **Hooks** : test réel Codex toujours à faire (non testé).

## 5. Reprise sur l'autre poste

```text
git pull
git log --oneline -3          # doit contenir 74049820
```

Puis, pour lancer les serveurs : ouvrir Terminal Keeper, activer `Server (groupe)` (à condition que `Server` ne tourne pas).

Pour réinstaller l'outil de suivi : `scoop install mprocs`.

Les réglages Codex du poste (`~/.codex/config.toml`) ne se transfèrent pas par Git : refaire les deux corrections (supprimer `memory_tool`, ajouter `project_doc_max_bytes`).

## 6. Décisions à prendre (coordinateur T427 ou exploitant)

- Intégrer ou non la demande d'orchestrateur unique au cadrage de T427, et sous quelle forme.
- Choisir la mise en œuvre : fichier de suivi versionné dans `DOC/`, ou outil existant (Task Manager, Superviseur).
- Décider du sort de `.vscode/settings.json`.
