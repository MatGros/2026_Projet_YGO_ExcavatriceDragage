# T427 — Bilan jalon nettoyage général (2026-12-05) — à valider par l'exploitant

Index (non commité) : `git diff --cached --name-status`
-     996 D
-     368 R

## Suppressions par zone
-     231 TOOLS/TEST_AUTO_CI
-     215 TOOLS/AGENT_SUPERVISOR
-     182 DOC/WFLOW
-     134 CODE_XML/J_SUPERVISION
-      61 ARCHIVES/Tools
-      41 CODE_XML/H_TREUILS_BENNE
-      27 TOOLS/AGENT_WORKFLOW
-      15 CODE_XML/E_CODEURS
-      14 CODE_XML/L_SIMULATION
-      13 CODE_XML/A_COMMUN
-      12 CODE_XML/I_TRANSLATION
-      11 CODE_XML/G_CYCLE
-       7 CODE_XML/M_MAIN
-       6 CODE_XML/C_DIAG_RESEAUX
-       6 CODE_XML/B_AU_SECURITE
-       5 .tmpsandbox/t429_essai
-       4 CODE_XML/D_JOYSTICK
-       3 .tmpsandbox/t429_audit
-       2 DOC/AF
-       2 CODE_XML/F_MODES
-       1 TOOLS/PLC_CSV_SNAPSHOT
-       1 SUPERVISOR_UI_SNAPSHOT.txt
-       1 reponse.md
-       1 CODE_XML/GVL_PERSISTENT.xml
-       1 .tmpsandbox/checkpoint_msg.txt

## Contrôles
- 3 revues indépendantes (lecture seule) : écarts corrigés (traces MES, fiches à constats machine, fichiers cités restaurés).
- Gates palier C : 10 échecs, tous préexistants (11 au départ ; G345 passé au vert).
- G200 liaison : PASS. G340 hors inventaires : 461 -> 235.
- Zones intactes : CODE/, CODE_BACKUP/, PRJ_CODESYS/, DOC/WFLOW/MISE_EN_SERVICE/, configs CLI, AGENTS.md.

## Commit proposé (sur accord)
`git commit` de l'index + DOC/WFLOW/TASKS.yaml (retrait T433)` — message : `chore(clean): nettoyage général T427 (DOC/WFLOW, ARCHIVES, CODE_XML, TEST_AUTO_CI, POC)`. Jamais `git add -A` (606 suppressions CODE_BACKUP non indexées hors lot). Pas de push.

## Décisions exploitant restantes
1. Accord commit. 2. Annuler T431/T432 + 90 champs contrat (T427-N1_CHEMINS_CONTRATS_A_METTRE_A_JOUR.md). 3. Superviseur étape 2 : arrêt 8082 + VALIDE /SKILLS. 4. CODE_XML/<objet>/ : ignore ou générateur. 5. Confirmer CODE_BACKUP (606 absents du disque).
