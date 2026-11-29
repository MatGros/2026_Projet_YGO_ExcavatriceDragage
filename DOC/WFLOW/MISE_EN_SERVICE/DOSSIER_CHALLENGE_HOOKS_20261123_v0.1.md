# Dossier de challenge — rationalisation des hooks du projet (23/11/2026)

> Préparé par TORC-CC10 pour `/challenge` (Étape 0 cadrage, Agent A Innovation, Agent B Red Team, Arbitrage C).
> Les agents du challenge n'ont **pas d'outils** : tout ce qui est nécessaire est dans ce fichier.
> Aucune modification n'a été faite. Les fichiers de garde sont protégés par la règle du projet.

## 1. Question posée
Le harnais de hooks (Claude Code) protège-t-il réellement la machine, et est-il utilisable ?
L'exploitant s'est retrouvé **bloqué en mise en service** avec des agents orchestrateur/coordinateur
« sans accès à certains dossiers projet/outils ». Consigne : **protéger, mais rester pragmatique avec l'usage réel.**
Arbitrer le plan de correction ci-dessous (lots A, B, C), son ordre, et ce qu'il faut ne PAS faire.

## 2. Contexte machine
Automate CODESYS pour machine de dragage : **sécurité machine réelle** (une erreur de logique a des
conséquences physiques). Le code `CODE/` n'atteint l'automate que par import manuel du bundle
(`CODE_XML/CODE_Bundle.xml`). Les hooks existent pour éviter l'écriture accidentelle dans le code machine,
la dérive de périmètre des tâches, et les livraisons annoncées sans contrôle de liaison.

## 3. Faits vérifiés à la source (preuve = fichier et ligne)
### Branchement et portée
- 8 scripts Python branchés dans `.claude/settings.json` : brief (UserPromptSubmit), pre_edit + scope_guard
  (Edit|Write|MultiEdit), shell_scope_guard (Bash|PowerShell), worktree_guard (EnterWorktree|Agent),
  post_edit (informatif), stop + workflow_attest (Stop). Hooks Git : pre-commit (bloque seulement un
  conflit sur `TASKS.yaml`), pre-push (informatif, retourne toujours 0).
- **Ces hooks ne s'appliquent qu'à Claude Code.** Codex, Antigravity et DSH n'en exécutent aucun.
  Des agents externes ont écrit dans `CODE/` (commits T417-C).
- Hooks globaux utilisateur (tous projets) : « Terminal Sessions » `agent-hook.sh` sur 7 événements dont
  PreToolUse et PostToolUse ; journal `agent-events.log` : 47,5 Mo, 98 984 lignes. Plugin Codex : hook Stop
  de 900 s, porte de revue désactivée.
- `onFailure: "block"` posé sur scope_guard, shell_scope_guard, worktree_guard : un crash ou un dépassement de
  délai du script bloque tout Bash/PowerShell/écriture/Agent (les scripts se tolèrent eux-mêmes, pas le harnais).

### Défauts de fiabilité (confirmés par deux audits indépendants)
1. `hook_pre_edit` : un transcript lisible **sans aucun `Read`** laisse passer ; il vérifie la demande d'un `Read`,
   pas son résultat.
2. Table des specs **inversée** : `CODE/E_CODEURS/` exige AF_Partie-10 (Winch) ; `CODE/H_TREUILS_BENNE/`
   exige AF_Partie-09 (Encoder).
3. Contrats introuvables : `task_scope.contract_for_task` cherche `*.yaml` dans le dossier de tâche ;
   `vigilance` et `task_socle` cherchent `*CONTRAT*.yaml`. Réalité : **7 contrats dans `CONTRACTS/`**,
   4 dans le dossier de tâche. Conséquence : périmètre vide, criticité ramenée à C2, socle incomplet.
4. Périmètre produit vide ⇒ **écriture autorisée** (hors deny-list).
5. Le garde shell n'applique que la deny-list, pas le périmètre ni la lecture préalable.
6. Garde shell : `mv` ne voit que la destination ; `git reset`, `sed -i`, `robocopy`, `xcopy`, `curl -o` non reconnus ;
   chemins avec espaces mal découpés ; variables shell (`$D`) invisibles.
7. **Dérogation** : le message exige « GO <chemin> » mais `citation_from_user` accepte **toute sous-chaîne
   de 2 caractères ou plus** d'un message humain. Un agent peut s'octroyer une dérogation (y compris sur
   `CODE/`, depuis le 18/11) avec « ok ». La protection dépend de l'honnêteté de l'agent.
8. Le drapeau `lecture_seule` du profil C4 (`vigilance.py`) n'est lu par **aucun** hook.
9. Les avertissements de `hook_post_edit` vont sur stderr avec exit 0 : **Claude ne les reçoit pas**.
10. `hook_workflow_attest` exige encore la ligne d'étape `━━` et le pied « ➡️ Choix », retirés par
    `AGENTS.md` le 15/11 ; il enregistre des manquements « M2 » à tort.
- Faux positif reproduit le 23/11 : un `>` dans un script en ligne (motif de regex) est lu comme une redirection
  vers un chemin ; si le dossier courant est dans un dossier protégé, la commande est refusée.
- `.claude/settings.local.json` : **versionné sur GitHub**, 159 règles `allow`, dont `Bash(*)`, `PowerShell(*)`
  et `Bash(git -c core.hooksPath=/dev/null commit ...)` (commit en coupant les hooks Git). Aucune règle `deny`.
- Auto-protection incomplète : `hook_worktree_guard`, `hook_session_brief`, `pre_commit_scope`, `pre_push_guard`,
  `task_socle`, `vigilance`, `terminal_title` ne sont pas dans la deny-list des gardes.

### Usage réel (journal des gardes, 13→23/11)
- 15 342 écritures et 1 787 commandes shell tracées ; **88 refus (0,5 %)** : 54 « interdit », 31 « hors périmètre »,
  3 shell. Pendant la mise en service (17-18/11) : 22 refus, **tous dans une seule session** (TORC), aucun pour
  les agents orchestrateur/coordinateur. Le garde de worktree et les refus de permissions ne sont pas tracés.
- Manquements enregistrés : **14 478 « M11 » sur 14 574 (99 %)** — écritures détectées par git mais « non tracées »,
  rapportées à chaque tour sans dédoublonnage.
- Coût : `hook_pre_edit` relit le transcript en entier à chaque édition de `.st` (transcripts jusqu'à 68 Mo,
  délai 30 s) ; Python seul : 0,10 s ; garde shell : 0,28 s par commande.

## 4. Décisions déjà prises par l'exploitant (à ne pas rouvrir sans fait nouveau)
- Garde de périmètre : **signaler par défaut, refuser seulement C3/C4**. Deny-list dure (code machine, réglages,
  gardes) **inchangée**.
- Hooks globaux : **retirer PreToolUse et PostToolUse** de Terminal Sessions, garder le reste.
- Shell : **ne pas retirer** l'autorisation, ajouter des règles `deny` pour les commandes destructives
  (`git reset --hard`, `git clean`, `git push --force`, `git checkout .`, `git restore .`, `git stash`, `rm -rf`,
  `Remove-Item -Recurse -Force`), et sortir `settings.local.json` du dépôt.
- Règle du projet : tout fichier de garde ne s'ouvre que par la phrase exacte « GO <chemin> » de l'exploitant.

## 5. Plan à arbitrer
**Lot A (ce qui bloque aujourd'hui)** : `settings.json` (ajouter `NotebookEdit`, délai de `hook_stop` 250 s,
retirer `onFailure: block`) ; `hook_scope_guard` (défaut `report`) ; `hook_shell_scope_guard` (ignorer les jetons
qui ne sont pas des chemins ; ajouter `git mv` source, `sed -i`, `robocopy`, `xcopy`, `curl -o`) ; réglages globaux.
**Lot B (fiabilité)** : découverte des contrats dans `CONTRACTS/` (3 scripts) ; durcir la dérogation (motif =
`GO <chemin>` complet, pas une sous-chaîne) ; corriger la table des specs ; `hook_pre_edit` : bloquer si le
transcript est lisible mais sans `Read` requis ; `hook_post_edit` : sortie visible par Claude ; `hook_workflow_attest` :
aligner sur `AGENTS.md` et dédoublonner M11 ; compléter la deny-list d'auto-protection.
**Lot C** : règles `deny` du shell, retirer la règle `core.hooksPath=/dev/null`, `git rm --cached settings.local.json`.

## 6. Points que le challenge doit trancher
1. Corriger la découverte des contrats **rend le garde de périmètre effectif** (aujourd'hui souvent aveugle) :
   est-ce compatible avec « signalement par défaut », ou faut-il le faire après avoir observé en mode `report` ?
2. Durcir la dérogation (point 7) avant tout le reste : risque de verrouiller l'exploitant lui-même ? Quel
   format minimal (`GO <chemin>`, longueur, message humain uniquement, hors citation) ?
3. Retirer `onFailure: block` : gain de disponibilité contre risque d'un garde cassé qui laisse tout passer.
   Faut-il une alerte visible quand un garde plante ?
4. Les hooks ne couvrent pas Codex, Antigravity, DSH : que faire (documenter, protéger côté Git avec un hook
   `pre-commit` bloquant sur `CODE/`, ACL Windows, autre) ?
5. Les règles `deny` suffisent-elles à remplacer l'autorisation totale du shell, ou faut-il `ask` ?
6. Ordre optimal (A, B, C) et ce qu'il ne faut surtout pas faire en pleine période de mise en service.

## 7. Non-objectifs
Ne rien modifier maintenant. Pas de refonte complète du harnais. Pas de désactivation des gardes du code machine.
Pas d'exigence de couvrir un contournement délibéré par un agent malveillant (limite assumée), mais pas de
protection qui dépende d'une simple déclaration de l'agent.
