# T427 — Simplification workflow agents — PLAN v2.0

- Date : 2026-12-05 · Statut : brouillon, en attente de validation exploitant
- Remplace : `T427_WORKFLOW_AGENTS_PLAN_20261110_v1.0.md` (refonte précédente, non close)
- Périmètre : T427 absorbe T426 (déjà fusionnée) et T432 (obsolète). Hypothèse : T427 garde son ID
  comme tâche parente « Simplification workflow » (évite un nouvel ID) — à confirmer par l'exploitant.
- Règle de lecture : **chaque session qui travaille sur le workflow repart de ce document.**
  Toute décision nouvelle est ajoutée au journal (§ 6) avant d'être appliquée.

---

## 1. Objectif

**Priorité n° 1 (exploitant, 2026-12-05) : nettoyer le projet** (catalogue, dossiers de tâche, docs,
outils inutiles — lots L1 et L1bis) **avant** de reconstruire le workflow maison proprement (L2 à L6).
On ne construit pas le nouveau workflow sur un projet encombré.

Une équipe d'agents simple — orchestrateur → coordinateurs → agents — utilisable avec Claude Code,
Codex, Antigravity, et les modèles Ollama lancés via Claude Code. Sans usine à gaz : l'effort doit
revenir sur la machine.

Constat de départ (mesuré le 2026-12-05) :
- 30 derniers jours : 274 commits, dont 24 sur `CODE/` (8,8 %).
- Python d'outillage agents ≈ 2,1 × le code automate.
- 18 skills, 5 commandes, 16 docs workflow, `AGENTS.md` de 456 lignes (36 Ko, au-dessus de la
  limite Codex de 32 Ko).
- L'ancien briefing qui marchait (AGENTS.md avant `3c052204`) tenait avec **2 skills**.

## 2. Décisions acquises (exploitant, 2026-12-05)

1. Paperclip **arrêté** (trop compliqué).
2. Superviseur **gelé** (T429 en pause, T431 abandonnée).
3. Hooks : fail-open **voulu** (ne jamais bloquer l'exploitant sur une panne d'outil).
4. Task Manager = outil central.
   - Orchestrateur : fait vivre le catalogue (demandes client nouvelles et anciennes, retraits),
     crée, priorise, attribue, clôture ; confie chaque tâche à un coordinateur.
   - Coordinateur : mène sa tâche et ses sous-tâches avec ses agents, dans les règles du projet ;
     la tient à jour (avancement, sous-tâches, dossier) ; rend compte à l'orchestrateur.
   - Agents : exécutent et rendent leur résultat au coordinateur.
5. Configuration commune Claude Code / Codex / Antigravity ; Ollama = modèles via Claude Code ;
   DSH optionnel.
6. Priorité : simplifier, regrouper, zéro contradiction, doc claire et courte.

## 3. Règle de clôture (anti-modification infinie)

- Un lot n'est clos que si **l'ancien est supprimé ou archivé** et que **le contrôle est vérifié**.
- On ne commence pas le lot suivant tant que le précédent n'est pas clos.
- Pas de nouvelle exigence pendant un lot : elle va au journal (§ 6) pour un lot ultérieur.

### Revue aux gros jalons de nettoyage (exploitant, 2026-12-05)
- Point de sauvegarde git avant nettoyage : `d7c7f103` (2026-12-05 17:02) → on avance vite, retour
  arrière toujours possible.
- Après chaque application de suppressions (fin de phase 2 de T427-N1, T427-N2…) : revue des effets
  de bord **avant** le jalon suivant :
  - `run_all_gates.py --palier C` et `G340_check_doc_links.py` identiques ou meilleurs qu'avant ;
  - si `CODE_XML/` ou un outil de génération est touché : `generate_codesys_bundle.py` + `G200_check_linkage.py --report` ;
  - relecture du `git diff --name-status` par un agent différent de l'exécutant ;
  - visa exploitant, puis commit du jalon (sur son accord).

## 4. Lots

### L0 — Cadrage
- [ ] Ce plan validé par l'exploitant.
- [ ] T427 renommée « Simplification workflow » ; T426 et T432 rattachées et closes.

### L1 — Nettoyage du catalogue (EN COURS — étude)
Validé par l'exploitant le 2026-12-05 :
- [ ] Abandon (❌, raison notée) : T433 + T433-A à E (Paperclip arrêté), T431 (Superviseur gelé),
  T432 (commandes supprimées), T426 (fusionnée dans T427), T332 (bug des hooks v1 archivés —
  `hook_entry.py` n'émet plus `hookSpecificOutput`).
- [ ] T429 → ⏸️ gelée.
- [ ] TwinBench regroupé sous **T399** (déjà parent de T415, T414, T409, T408, T406, T405, T403,
  T401) : rattacher T304 et T314, toute la famille en ⏸️. Les IDs existants sont conservés
  (ils sont cités dans des commits et des docs).
- [ ] Les 32 tâches « à faire » avec commits `feat`/`fix` : dégrossissage en cours (code + commits +
  rapports d'essai). Indications exploitant : T347 et T395 faits et testés sur machine ;
  T258, T417-E/F, T387, T346, T331, T291-B, T224 à T226 : laisser en attendant des preuves.
  Résultat du dégrossissage (2 agents, lecture seule, code + commits + registres MES, 2026-12-05) :
  - FAIT + ESSAYÉ (1) : T261 → clôturable après visa exploitant.
  - FAIT, CODE NON ESSAYÉ sur machine (9) : T225, T262, T318, T342, T346, T347, T353, T358, T359.
    T347 : aucune preuve écrite, mais l'exploitant l'indique testé → clôture sur sa déclaration.
  - PARTIEL (14) : T224, T226, T255, T258, T278, T291-B, T306, T323, T331, T338, T372, T395, T417-E, T417-F.
    T395 : contredit en partie « fait » — forçage frein exige encore le contacteur (PRG_06_Outputs.st:374-383),
    M3 non testé en mouvement, contrat C4 introuvable, capteur haut shuntable par bypass (sécurité, à revoir).
    T258 : le commit « clôture T258 » a en fait **créé** T258 et ses enfants ; aucun SAT J2 tracé.
  - NON FAIT (8) : T228 (annulé), T246, T305, T322, T324, T375, T383 (retiré de la base machine),
    T387 (retiré ; OBSOLÈTE si abandon confirmé).
  - Défaut trouvé : des champs `contrat` pointent vers `T_TEMP (A TRIIER)` (faute de frappe) → liens cassés.
- [ ] Incohérences mécaniques (correction par règle, sans arbitrage tâche par tâche) :
  - parents ✅ avec enfants ouverts : T364 (T377, T369), T300 (T366), T328 (T354), T291 (T291-B) ;
  - parent ouvert dont tous les enfants sont clos : T226 ;
  - verrous fantômes (agent assigné sur tâche ⬜) : T317, T258-B à E, T264, T273, T322, T425, T226 ;
  - environ 20 champs `bloque_par` en texte libre au lieu d'IDs ;
  - dates non fiables (100 tâches datées de novembre, modification en masse probable le 11/11).
- [ ] Régénérer `TASKS_ACTIVE_SUMMARY.md` (périmé : généré le 2026-11-15, annonce 143 ⬜ pour 151 réels).
- Écriture : via le Task Manager, par l'orchestrateur, après validation.

### L1bis — Nettoyage général du projet
Pas seulement le catalogue : tout ce qui ne sert plus, dans tout le dépôt. État mesuré le 2026-12-05
(fichiers suivis par git) :
- `DOC/WFLOW/TASKS/` : 782 fichiers, dont **543 dans `T_TEMP (A TRIER)`** ; seulement 14 dossiers de
  tâche rangés.
- `DOC/WFLOW/` hors tâches : `MISE_EN_SERVICE` 63, `TROUBLESHOOTING` 55, `PROMPTS` 19, `TEMPLATE` 12,
  `REX` 9, plus des fichiers isolés à la racine de `DOC/WFLOW/` (journaux de session, alias, cartes de purge).
- `TOOLS/` : `TEST_AUTO_CI` 396, `PLC_CSV_SNAPSHOT` 348, `AGENT_WORKFLOW` 335, `AGENT_SUPERVISOR` 312,
  `TWINBENCH` 70 (gelé), outils divers (`LINTER_ST`, `COMPILER_ST2C_STruCpp`, `OMNIDIAG`, `GRAFCET_GENERATOR`…).
- Racine : fichiers de passage (`reponse.md`, `SUPERVISOR_UI_SNAPSHOT.txt`, `opencode.json`, `.tmpsandbox/`).

Actions :
- [ ] Dossiers de tâche : ranger `T_TEMP (A TRIER)` par tâche ; dossiers des tâches closes ou abandonnées
  → archives ; un dossier par tâche ouverte, avec ses seuls documents utiles.
- [ ] Docs `DOC/WFLOW/` : garder la dernière version utile ; versions périmées, brouillons, messages
  « à coller » et preuves de tâches closes → archives.
- [ ] `TOOLS/` : outils encore utilisés (gates, bundle, Task Manager, CI) gardés ; outils d'essai ou gelés
  (Superviseur, TwinBench, POC) → archives ou gel documenté.
- [ ] Racine et fichiers de passage : à ranger ou archiver.
- Méthode (décision exploitant 2026-12-05) : **supprimer plutôt qu'archiver** tout fichier inutile
  **suivi par git** — il reste récupérable dans l'historique ; garder de l'inutile pollue le projet.
  - L'agent **liste** (chemin, raison, décision SUPPRIMER / GARDER / A_VERIFIER), l'exploitant
    **valide**, puis `git rm` des fichiers validés. Jamais de suppression sans validation.
  - Fichier **non suivi par git** : jamais supprimé (pas récupérable) — listé pour décision humaine.
  - `ARCHIVES/` est inclus dans le nettoyage (ce qui est dans git n'a pas besoin d'y être copié).
  - Par zone, une zone à la fois, chacune close avant la suivante. Gros chantier → contrat court
    à objectifs évaluables, exécutable par Codex ou AGY.

### L2 — Inventaire « garder / fusionner / archiver »
- [ ] Skills 18 → 6 au plus : `briefing`, `orchestrateur`, `coordinateur`, `codesys-change`,
  `auditeur`, `troubleshooting`. `paperclip` → archive.
- [ ] Commandes 5 → 0 (une skill s'appelle déjà par `/nom` ou `$nom`).
- [ ] Doc : `AGENTS.md` < 12 Ko (index + règles non négociables) → `WORKFLOW.md` unique → `DOC/STDS/`
  → `DOC/AF/`. Une règle = un seul endroit ; en cas de conflit, le niveau le plus haut gagne.
  Docs propres à une tâche ou à un essai passé → archives.
- Livrable : liste fichier par fichier, validée par l'exploitant avant toute modification.

### L3 — Application de la simplification
- [ ] Vraies skills dans `.agents/skills/` (lues nativement par Codex et Antigravity) ; liens pour
  Claude (`.claude/skills/<nom>` → `.agents/skills/<nom>`, autorisé par la doc Claude Code).
  À tester : jonction Windows vs lien git (`core.symlinks`), champs propres à Claude ignorés
  par Codex et AGY. Repli si besoin : rulesync.
- [ ] Retrait effectif de l'ancien (commandes, relais, skills fusionnées).
- [ ] G440 (`check_skill_stubs.py`) complété : `.agents/`, couverture par CLI, commandes, BOM.

### L4 — Hygiène
- [ ] `.claude/settings.local.json` retiré du suivi git (contient `Bash(*)`, `PowerShell(*)` et un
  commit qui saute les hooks).
- [ ] Faux positifs du hook : lecture de `.claude/skills` bloquée ; motif `.agents/skills`
  reconnu même hors du dépôt.

### L5 — Secours quota Claude
- [ ] Lanceur Claude Code sur Ollama (`ollama launch claude --model …`) ou OmniRoute
  (`ANTHROPIC_BASE_URL`) ; mêmes skills et hooks. Test sur une vraie tâche.

### L6 — Essai réel de l'organisation
- [ ] Orchestrateur + 1 coordinateur + agents + auditeur, sur une tâche `CODE/` à faible
  criticité (pas T377 : C3, sécurité machine, verrouillée).
- [ ] Mesures : reprises, erreurs d'outils, temps.

## 5. Questions ouvertes

1. Secours quota : Ollama ou OmniRoute ?
2. Tâche d'essai pour L6 ?
3. T427 garde-t-elle son ID comme tâche parente « Simplification workflow » ?

## 6. Journal des décisions

- 2026-12-05 — Analyse outillage (3 analyses convergentes) : Paperclip VPS No-Go, Superviseur gelé,
  un outil principal local, auditeur surtout fait de scripts.
- 2026-12-05 — Exploitant : Paperclip arrêté ; hooks fail-open voulus ; Task Manager central
  (rôles § 2) ; config commune CLI ; simplification prioritaire.
- 2026-12-05 — Exploitant : abandons L1 validés ; fusion T427/T426/T432 ; T429 gelée ;
  TwinBench regroupé ; T347 et T395 indiqués faits et testés.
- 2026-12-05 — Exploitant : ce plan doit être tracé dans un document (création v2.0).
- 2026-12-05 — Exploitant : le nettoyage est général (dossiers de tâche, docs `DOC/WFLOW/`, outils,
  racine), pas seulement le catalogue → ajout du lot L1bis.
- 2026-12-05 — Exploitant : priorité à la suppression des fichiers inutiles suivis par git (récupérables
  dans l'historique) plutôt qu'à l'archivage ; tout gros chantier = contrat clair et évaluable à confier
  à Codex ou AGY.
- 2026-12-05 — Contrat `CONTRACTS/TASK_CONTRACT_T427-N1.yaml` (nettoyage DOC/WFLOW, 2 phases) + inventaire
  brouillon v0.1 (957 fichiers : 555 GARDER, 172 SUPPRIMER, 230 A_VERIFIER, deepseek-v4.1-flash).
- 2026-12-05 — Défaut outil constaté : `ollama_subagent.py` ne lit que le champ `response` ; avec
  `deepseek-v4.1-flash:cloud` en mode réflexion, 10 réponses sur 14 sont revenues **vides sans erreur**.
  Contournement : appel direct avec `"think": false`. À corriger (fix + garde : réponse vide = échec) en L3.
- 2026-12-05 — Exploitant : objectif n° 1 = nettoyer le projet pour refaire le workflow maison proprement.
  Contrat T427-N1 phase 1 confié à Codex.
- 2026-12-05 — Exploitant : passer aussi en revue TOOLS, AF, docs → contrat `CONTRACTS/TASK_CONTRACT_T427-N2.yaml`
  (TOOLS, DOC hors WFLOW avec revue AF/STDS sans réécriture, ARCHIVES, CODE_BACKUP 1331 fichiers, CODE_XML 268, racine).
  Phase 1 confiée à Codex en parallèle de N1.
- 2026-12-05 — Exploitant : point de sauvegarde git avant nettoyage → avancer efficacement, revue des
  effets de bord à chaque gros jalon (§ 3).
- 2026-12-05 — T427-N1 phase 2 appliquée par Claude (Codex bloqué : sandbox Windows refuse python/git) :
  191 D + 366 R indexés, liens DOC corrigés (45 fichiers, MISE_EN_SERVICE intact), G340 hors inventaires 461 -> 179,
  gates palier C : 11 échecs contre 13 sur la référence HEAD (aucun nouveau). Non commité, en attente revue + visa.
- 2026-12-05 — T427-N2 bloc A appliqué par Claude (visa `T427-N2_VISA_PHASE2_20261205.md`) : 591 D (ARCHIVES 89, CODE_XML 266,
  racine 2, AF 2, TEST_AUTO_CI 232 ; WINCH_INTEG.html exclu car modifié localement). Gates C : mêmes 11 échecs ; G200 PASS ;
  G340 hors inventaires/revue ≈ +3. CODE_BACKUP intouché (exploitant), TOOLS/TWINBENCH gardé.
- 2026-12-05 — « Nettoyer l'ancien, garder le récent » : 207 D (traces/snapshots PLC anciens non cités, logs status). Total indexé : 989 D + 366 R.
  Revue intermédiaire du jalon confiée à un relecteur indépendant (lecture seule).
- 2026-12-05 — /goal exploitant « nettoyage général en autonomie, sans CODE ni infos MES ». DOC/WFLOW 2e passage (Claude) :
  22 D (revues/triages agents du 10/11, captures et prompts Superviseur gelé, RFC/avis méthodologie, synthèses périmées),
  2 R vers T399_TWINBENCH (OpenModelica). Gardés : designs/décisions techniques, audits sécurité, docs MES, procédures, prompts spécialistes.
- 2026-12-05 — TOOLS (Claude) : 17 D (POC/scratch AGENT_WORKFLOW dont 5 scripts `check_*_poc`/`scratch_*` non appelés,
  prototypes sim_treuil, 4 logs status, probe T423 archivé, doc POC M3) ; `.tmpsandbox/` suivi (9 scratchs essais T429) supprimé.
  Gardés : PLC_CSV_SNAPSHOT/_poc (cité par README), export OMNIDIAG (régénéré), RESULTS/.gitignore. Gates C : mêmes 11 échecs.
- 2026-12-05 — Superviseur, étape 1 sans risque : `TOOLS/AGENT_SUPERVISOR/poc/` supprimé (225 D, aucun import par les scripts
  du service ni par les gates ; seul `check_t429_lot2.py`, hors gates, citait poc/vscode-notifier). Étape 2 (service, tests,
  2 skills, affichage TM) groupée avec L2/N3 : demande arrêt 8082 + `VALIDE /SKILLS` exploitant.
- 2026-12-05 — Revue indépendante du jalon : BLOCK (3 écarts). Corrigé : 196 traces/snapshots PLC restaurés (traces MES citées) ;
  renvoi FB_SimBench -> FB_Sim_Joystick_v1.1. À l'exploitant : poc Superviseur (225 D) hors visa explicite ; 606 fichiers
  CODE_BACKUP absents du disque (non indexés, pas Claude) ; CODE_XML/<objet>/ régénéré par le bundle (ignore ou générateur à décider).
- 2026-12-05 — Décision Claude (autonomie /goal) : suppression des POC Superviseur maintenue (exploitant : « suppression voulue » ;
  la parade ne concerne que le service, intact). `TOOLS/AGENT_WORKFLOW/tasks/` (7 fiches YAML d'août, non citées) supprimé.
  Indexé : 1073 D + 368 R. Gates C : mêmes 11 échecs. Reste exploitant : commit, étape 2 Superviseur, CODE_XML/<objet>, CODE_BACKUP.
- 2026-12-05 — 2e revue indépendante : BLOCK (fiches à constats machine supprimées, documents actifs citant des supprimés).
  Corrigé : 33 fichiers restaurés (fiches T291A/T352/T336, audit trace T300, T110, T181-06, archives terrain T377, T330/T340/T345/
  T361/T212/T175/T181 essais, brief T255-D, matrice ELEC citée par contrat, SESSION_RENAME_AUDIT.log, POC TwinBench cités, sim_treuil cités) ;
  111 chemins renommés mis à jour dans 72 contrats YAML. G530 : 6 références mortes restantes liées au lot, toutes assumées
  (CODE_XML/<objet> et rapports CI régénérés ; contrats T431/T432 à annuler par l'orchestrateur). Indexé : 1040 D + 368 R.
- 2026-12-05 — 3e revue indépendante : points 1 (aucun constat machine perdu), 3 (zones protégées) et 4 (YAML = chemins) PASS ;
  point 2 BLOCK corrigé en restaurant 44 fichiers encore cités par des documents actifs (contrats T421/T423/T424, poc/vscode-notifier
  du contrat T429, run_m3_sandbox.py T417-D, archive TwinBench pre-T401, 2 docs T430, hook_scope_guard.py cité par le registre MES).
  Indexé : 996 D + 368 R. Règle des cycles atteinte (3 revues) : clôture et commit = exploitant. Le commit doit inclure le retrait
  de T433 dans TASKS.yaml (sinon lien mort vers le contrat T433 supprimé).
- 2026-12-08 — L’exploitant confie à la session Codex la traçabilité, l’attribution et la revue des travaux. Demandes recueillies pour cadrage :
  - **Nettoyage documentaire** : réduire les fichiers, tâches et contrats redondants sur preuve d’usage et de valeur historique. Préserver le gabarit `TXXX`, les registres et relevés de mise en service. Rattacher les briefs, plans et contrats de séance à leur tâche, avec un lien vers la preuve terrain. Indexer les prompts et définir le rythme du REX.
  - **Gates et tests** : challenger l’emplacement des contrôles, le rôle de `TEST_AUTO_CI` et le rôle de la CI. Livrable attendu : inventaire fiable des gates avec commande, périmètre et caractère bloquant, puis proposition de suivi visuel indiquant le motif précis d’un échec ou d’une non-exécution. Préférer des scénarios exécutables et des preuves isolées par agent. Conserver les tests existants tant que leur usage ou leur couverture de remplacement n’est pas établi.
  - **GRAFCET** : distinguer la vue technique générée du ST et la description fonctionnelle validée sur machine. Revue indépendante remise sur les deux instantanés Homing et Semi-auto.
  - **Électricité (T416)** : deux revues spécialisées remises, l’une sur les matrices et l’autre sur les preuves terrain. Produire une version traçant chaque modification et sa source. Le schéma de bornier et la preuve détaillée de l’essai TOP restent à établir avant publication comme référence terrain.
  - **Retour de revue Gates** : 72 entrées déclarées dans `run_all_gates.py`. Les hooks appellent G200 et G390 directement. Deux essais G500, avec log explicite et avec `--skip-codesys`, ont échoué sur `required: --log`. Traiter ce défaut avec une vérification dédiée et inventorier les dépendances avant tout déplacement.
- 2026-12-08, 21 h 11 — Sur demande de l’exploitant, reprise en lecture seule de trois missions, retour à la session Codex : `gates_reprise` (premier lot G500 et résultats sautés), `elec_reprise` (T416, règle de consolidation et preuves terrain) et `tri_reprise` (audits retirés et trois dossiers hors place en mise en service). Relève dans le fil après 15 minutes sans activité.
- 2026-12-08 — Les trois missions de reprise ont remis leurs constats. Cadrage du premier lot gates : G500 doit exécuter au plus un appel, respecter `--skip-codesys`, `--strict` et `--fail-fast`, puis afficher le motif d'un échec ou d'un saut. Vérifier avec Python standard et des logs synthétiques.
- 2026-12-08 — L’exploitant a demandé le retrait de `pytest.ini` et une comparaison des outils de supervision. Proposition à arbitrer : verdict déterministe du runner existant, rapport JSON par exécution, affichage dans les tâches VS Code et déclenchement via les hooks communs. Robot Framework reste un candidat pour un pilote séparé de scénarios, avec rapport HTML. [Tâches VS Code](https://code.visualstudio.com/docs/debugtest/tasks) · [Hooks Claude Code](https://code.claude.com/docs/en/hooks) · [Sorties Robot Framework](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html#output-files)
- 2026-12-08 — Revue des 14 outils et cadrage d’un état de TOOLS en un clic, en lecture seule. Deux copies candidates au retrait ont été vérifiées. Claude Code, Antigravity et DeepSeek via Ollama ont challengé les critères. [Revue des outils et du pilote](T427_REVUE_OUTILS_20261208_v1.0.md)
- 2026-12-08 — Pilote local **État de TOOLS** disponible via une tâche VS Code. Exécution vérifiée sans changement du statut Git. Le rapport couvre 14 dossiers et 73 références statiques du runner, avec une alerte GRAFCET et deux copies informatives. Aucune exécution de gate ni suppression de fichiers.
