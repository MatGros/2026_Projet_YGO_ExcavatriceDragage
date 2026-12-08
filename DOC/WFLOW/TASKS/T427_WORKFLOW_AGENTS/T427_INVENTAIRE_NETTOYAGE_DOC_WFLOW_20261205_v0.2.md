# T427 — Inventaire de nettoyage DOC/WFLOW — v0.2 (2026-12-05)

- Contrat : `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/CONTRACTS/TASK_CONTRACT_T427-N1.yaml` (Phase 1 — inventaire seul, aucune modification).
- Source : 100 % des fichiers suivis par git sous `DOC/WFLOW/` (`git ls-files DOC/WFLOW` = **957** fichiers), statuts recalculés sur `DOC/WFLOW/TASKS.yaml` du 2026-12-05 (236 tâches : 145 ⬜, 4 ⏳, 6 ⏸️, 73 ✅, 8 ❌ ; T433 et T433-A..E retirées).
- Totaux v0.2 : **GARDER 532** · **SUPPRIMER 157** · **A_VERIFIER 268** (total = 957).
- Dont `DOC/WFLOW/TASKS/T_TEMP (A TRIER)/` (543 fichiers) : GARDER 319 · SUPPRIMER 120 · A_VERIFIER 104.
- Corrections clés par rapport à v0.1 :
  - **R5 (`DOC/WFLOW/MISE_EN_SERVICE/`)** : 63/63 passés en `A_VERIFIER` (v0.1 proposait 4 `SUPPRIMER` et 11 `GARDER` sans visa).
  - **Cohérence des dossiers cibles (R2)** : 1 dossier canonique unique par ID de tâche (31 tâches avaient plusieurs dossiers cibles contradictoires en v0.1).
  - **T433 (retirée de `TASKS.yaml`)** : `SUPPRIMER` (R1).
  - **T431, T432, T426, T332** : encore ouvertes dans `TASKS.yaml` mais abandon validé dans le plan T427 v2.0 §4 L1 → passées en `A_VERIFIER` pour confirmation de suppression au visa (hors versions antérieures R3).
  - **T314 (`⏸️`) et T415-G (`⬜`)** : TwinBench en pause (non abandonnée) → corrigées de `SUPPRIMER` en `GARDER` (R2).
  - **T427 plan v1.0** : passé en `A_VERIFIER` (encore cité dans `AGENTS.md`, plan v2.0 brouillon).
  - **T429 prompts ponctuels** : passés en `A_VERIFIER` (T429 encore `⏳` dans `TASKS.yaml`, gelée en plan v2.0).
- Fichiers **non suivis par git** sous `DOC/WFLOW/` (R6 — jamais supprimés, listés pour information uniquement, hors décompte des 957 fichiers suivis) :
  - `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/CONTRACTS/TASK_CONTRACT_T427-N1.yaml`
  - `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/CONTRACTS/TASK_CONTRACT_T427-N2.yaml`
  - `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_INVENTAIRE_NETTOYAGE_DOC_WFLOW_20261205_v0.1.md`
  - `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_PLAN_20261205_v2.0.md`
  - `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_INVENTAIRE_NETTOYAGE_DOC_WFLOW_20261205_v0.2.md` (ce fichier)

Format : `chemin | décision | raison | statut des tâches citées (? = absente du catalogue, - = aucune tâche citée)`

DOC/WFLOW/AGENT_SUPERVISION.html | A_VERIFIER | doc supervision agent, sujet gelé T429 | statut tâches: -
DOC/WFLOW/COMMIT_MAP_PURGE_20261123.txt | A_VERIFIER | table correspondance commits, référence transverse utile | statut tâches: -
DOC/WFLOW/DIAGRAMS/GRAFCET_HOMING.md | A_VERIFIER | GRAFCET homing, doc référence machine | statut tâches: -
DOC/WFLOW/DIAGRAMS/GRAFCET_SEMIAUTO.md | A_VERIFIER | GRAFCET semi-auto, doc référence machine | statut tâches: -
DOC/WFLOW/ELEC/MATRICE_CABLAGE_IO_SCHEMA_ELECTRIQUE.xlsx | SUPPRIMER | version sans date, doublon antérieur | statut tâches: -
DOC/WFLOW/ELEC/MATRICE_CABLAGE_IO_SCHEMA_ELECTRIQUE_20261006.xlsx | SUPPRIMER | version antérieure, garder 20261008 | statut tâches: -
DOC/WFLOW/ELEC/MATRICE_CABLAGE_IO_SCHEMA_ELECTRIQUE_20261007.xlsx | SUPPRIMER | version antérieure, garder 20261008 | statut tâches: -
DOC/WFLOW/ELEC/MATRICE_CABLAGE_IO_SCHEMA_ELECTRIQUE_20261008.xlsx | GARDER(DOC/WFLOW/ELEC/) | version la plus récente matrice câblage | statut tâches: -
DOC/WFLOW/ELEC/PLAN_CABLAGE_MAINT_N2_Boutons_Moteurs.md | A_VERIFIER | plan câblage machine, doc référence | statut tâches: -
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/HYPOTHESES_SIM_M3_20261104.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/ETUDES/ANALYSES_T417/SESSION_T417CD_EXPORT_20261104.txt | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, export session | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_E_PLANT_PREDICTIONS_20261104T013500.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Ecarts_defaut_20261118_104150.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : relevé MES persistantes, avis requis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Ecarts_defaut_20261118_113233.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : relevé MES persistantes, avis requis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Ecarts_defaut_20261118_132931.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : relevé MES persistantes, avis requis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Ecarts_defaut_20261118_193908.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : relevé MES persistantes, avis requis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261117_100831.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : relevé MES persistantes, avis requis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261117_101458.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261117_125141.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261117_131027.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261117_154320.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261118_090310.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261118_090310.version.txt | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : métadonnée de version, liée aux CSV persistantes | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261118_130452.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261118_132910.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/Persistantes_20261118_191222.csv | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : CSV persistantes, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261117_PERSISTANTES/_derniere_version.txt | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : métadonnée de version, liée aux CSV persistantes | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/ETUDE_PILOTAGE_N2_SANS_JOYSTICK_20261118_v0.1.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : étude technique, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/ETUDE_SYNC_ACQUITTEMENT_20261118_v0.1.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : étude technique, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/GO_T417C_IMPL_CONTACT_TOP_20261118_v1.0.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T417_CONTACT_TOP/ (tâche T417 en pause) | statut tâches: T417=⏸️
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/MESSAGES_A_COLLER_AGENTS_NON_JOIGNABLES_20261118.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (jamais supprimé sans visa) ; candidat suppression : messages à coller, tâche non ouverte | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/MESSAGE_A_COLLER_T417-C_COUPURE_PUISSANCE_M3_20261118.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T417_CONTACT_TOP/ (tâche T417-C en cours) | statut tâches: T417-C=⏳
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/NOTE_COLLEGUE_IHM_BOUTON_JOYSTICK_MANU_N2_20261118.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : note technique, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/RELECTURE_6956366B_20261118_v0.1.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : relecture ponctuelle, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/SPEC_2_ABSENCES_CONTACT_TOP_20261118_v0.1.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (jamais supprimé sans visa) ; candidat suppression : version antérieure, v0.2 conservée | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/20261118_RELEVES/SPEC_2_ABSENCES_CONTACT_TOP_20261118_v0.2.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T417_CONTACT_TOP/ (version la plus haute, liée T417-C) | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/BRIEF_SOUS-TACHE_T377_DEMARRAGE_VERROU_CODEUR_AUTOTEST_AU_20261117_v0.1.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T377_DEMARRAGE_VERROU_CODEUR/ (tâche T377 en cours) | statut tâches: T377=⏳
DOC/WFLOW/MISE_EN_SERVICE/BRIEF_T427_GARDE_ECRITURE_AGENTS_NON_CLAUDE_20261117_v0.1.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T427_GARDE_ECRITURE/ (tâche T427 en pause) | statut tâches: T427=⏸️
DOC/WFLOW/MISE_EN_SERVICE/DOSSIER_CHALLENGE_HOOKS_20261123_v0.1.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : dossier de challenge, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/GO_T377-CC03_20261117_etude-demarrage.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (jamais supprimé sans visa) ; candidat suppression : tâche T377-C statut ? (close/retirée) | statut tâches: T377-C=?
DOC/WFLOW/MISE_EN_SERVICE/PATCH_MESSAGES_CAPTEUR_HAUT_ET_MOU_CABLE_20261117_v0.1.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : patch proposé non appliqué, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/PLAN_REFONTE_GRAFCET_HOMING_20261118_v1.0.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : plan de référence transverse, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/PROPOSITION_CORRECTIF_GARDE_ECRITURE_20261117_v0.1.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : proposition correctif, statut tâche non identifiable | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/RAPPORT_T328_FICHIERS_ET_CHANGEMENTS_20260920.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (jamais supprimé sans visa) ; candidat suppression : tâche T328 terminée, rapport ponctuel | statut tâches: T328=✅
DOC/WFLOW/MISE_EN_SERVICE/README.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : conventions du dossier, document de référence transverse | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_MES_PostMiseEnService_20260922.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_MES_Rapport_Mail_GCAM_20260915.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_MES_TEMOIGNAGE_M3_20261030.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_PrepaNextMES_20260926.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260807_1erDeplacementAvant17Aout.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260902.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260903.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260904.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260905.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260907.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260915.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260921.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260922.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260923.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261117.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261118.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Registre MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_VALEURS_TREUIL_STATUTS_v1.0.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Registre de valeurs, référence transverse possible | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REINTEGRATION_POST_MES_20261027_1707/R1_AX15D_T383.diff | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T383_AX15D/ (Tâche T383 ouverte) | statut tâches: T383=⬜
DOC/WFLOW/MISE_EN_SERVICE/REINTEGRATION_POST_MES_20261027_1707/R2_T387_BENNE_SECURITE.diff | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T387_BENNE_SECURITE/ (Tâche T387 ouverte) | statut tâches: T387=⬜
DOC/WFLOW/MISE_EN_SERVICE/REINTEGRATION_POST_MES_20261027_1707/R3_BANNIERE_T383_T387.diff | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T383_AX15D/ (Tâches T383 et T387 ouvertes) | statut tâches: T383=⬜,T387=⬜
DOC/WFLOW/MISE_EN_SERVICE/REINTEGRATION_POST_MES_20261027_1707/R4_SIMULATION_ET_PRG02.diff | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Diff sans tâche identifiée, contexte réintégration | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REINTEGRATION_POST_MES_20261027_1707/R5_DIVERS_NON_A_REINTEGRER.diff | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Diff sans tâche, contenu non réintégré | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REINTEGRATION_POST_MES_20261027_1707/REINTEGRATION_POST_MES_20261027_1707.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Registre de réintégration, référence transverse | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/REVUE_T417-C_MES_20261117.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T417-C_M3_SEMI_AUTO/ (Tâche T417-C en cours) | statut tâches: T417-C=⏳
DOC/WFLOW/MISE_EN_SERVICE/REVUE_TORC-CC10_MES_20261117.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Revue de session, statut tâche incertain | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/SUIVI_REFONTE_GRAFCET_HOMING_20261118_v0.1.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Suivi sans tâche identifiée, doute réel | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/T377-B_SPEC_DEFAUTS_DEMARRAGE_20261117_v0.1.md | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T377-B_DEFAUTS_DEMARRAGE/ (Tâche T377-B ouverte) | statut tâches: T377-B=⬜
DOC/WFLOW/MISE_EN_SERVICE/TASK_CONTRACT_T377-B.yaml | A_VERIFIER | R5 zone MISE_EN_SERVICE (validation exploitant requise) ; candidat déplacement vers DOC/WFLOW/TASKS/T377-B_DEFAUTS_DEMARRAGE/ (Tâche T377-B ouverte) | statut tâches: T377-B=⬜
DOC/WFLOW/MISE_EN_SERVICE/YGO_Memo_Traces_MES_17_18_Novembre_2026.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Mémo MES, jamais archiver sans avis | statut tâches: -
DOC/WFLOW/MISE_EN_SERVICE/YGO_Suivi_Investigations_M3_Bypass_AU.md | A_VERIFIER | R5 registre/relevé MES (jamais supprimé sans visa) : Suivi investigations, statut tâche incertain | statut tâches: -
DOC/WFLOW/PROMPTS/AGENTS/05_brief_recherche_moteur_treuil_benne.md | A_VERIFIER | Brief sans tâche, référence possible | statut tâches: -
DOC/WFLOW/PROMPTS/AGENTS/06_bilan_challenge_calage_treuil.md | A_VERIFIER | Bilan T317/T318, statut tâche inconnu | statut tâches: -
DOC/WFLOW/PROMPTS/AGENTS/07_BRIEF_T255-D_defaut_muet_FDC_bas.md | SUPPRIMER | Tâche T255-D terminée, brief ponctuel | statut tâches: T255-D=✅
DOC/WFLOW/PROMPTS/AGENTS/08_BRIEF_T330_P1P2_plan_v1_2.md | SUPPRIMER | Tâche T330 terminée, brief ponctuel | statut tâches: T330=✅
DOC/WFLOW/TASKS/T295_AX15B_BUCKET_OPEN_TIMEOUT/09_BRIEF_T295_timeout_benne_AX3.md | GARDER(DOC/WFLOW/TASKS/T295_AX15B_BUCKET_OPEN_TIMEOUT/) | Tâche T295 ouverte | statut tâches: T295=⬜
DOC/WFLOW/PROMPTS/AGENTS/10_ExempleOrchestrator.txt | SUPPRIMER | Exemple de session, temporaire | statut tâches: -
DOC/WFLOW/PROMPTS/PERSO/01_cadrage_expert_court.txt | SUPPRIMER | Prompt ponctuel, brouillon | statut tâches: -
DOC/WFLOW/PROMPTS/PERSO/02_cadrage_complet_inventaire.txt | SUPPRIMER | Prompt ponctuel, brouillon | statut tâches: -
DOC/WFLOW/PROMPTS/PERSO/03_IndustrialReview.md | A_VERIFIER | Prompt réutilisable, référence possible | statut tâches: -
DOC/WFLOW/PROMPTS/PERSO/04_Divers.md | A_VERIFIER | Prompt réutilisable, référence possible | statut tâches: -
DOC/WFLOW/PROMPTS/PERSO/prompts.html | SUPPRIMER | Doublon HTML de prompts.md | statut tâches: -
DOC/WFLOW/PROMPTS/PERSO/prompts.md | A_VERIFIER | Base de prompts, référence transverse possible | statut tâches: -
DOC/WFLOW/PROMPTS/SPECIALISTS/INDEX_PROMPTS_SPECIALISTS.md | A_VERIFIER | Index de référence transverse | statut tâches: -
DOC/WFLOW/PROMPTS/SPECIALISTS/PROMPT_FB_Agent_Challenger.md | A_VERIFIER | Prompt système, référence transverse | statut tâches: -
DOC/WFLOW/PROMPTS/SPECIALISTS/PROMPT_FB_Agent_HMI.md | A_VERIFIER | Prompt système, référence transverse | statut tâches: -
DOC/WFLOW/PROMPTS/SPECIALISTS/PROMPT_FB_Agent_PLC.md | A_VERIFIER | Prompt système, référence transverse | statut tâches: -
DOC/WFLOW/PROMPTS/SPECIALISTS/PROMPT_FB_Agent_Safety.md | A_VERIFIER | Prompt système, référence transverse | statut tâches: -
DOC/WFLOW/PROMPTS/SPECIALISTS/PROMPT_FB_Agent_Standards.md | A_VERIFIER | Prompt système, référence transverse | statut tâches: -
DOC/WFLOW/PROMPTS/SPECIALISTS/PROMPT_FB_Agent_Testing.md | A_VERIFIER | Prompt système, référence transverse | statut tâches: -
DOC/WFLOW/TASKS/T306_ROTATION_PHASE/NOTE_APPLICATION_T306_PHASE1_INJECTION_SIM_20260922.md | GARDER(DOC/WFLOW/TASKS/T306_ROTATION_PHASE/) | Tâche T306 ouverte | statut tâches: T306=⬜
DOC/WFLOW/TASKS/T403_AIGUILLAGE_M3_OPENMODELICA/NOTE_APPLICATION_T403_AIGUILLAGE_M3_OPENMODELICA_20260927.md | GARDER(DOC/WFLOW/TASKS/T403_AIGUILLAGE_M3_OPENMODELICA/) | Tâche T403 ouverte | statut tâches: T403=⬜
DOC/WFLOW/REX/NOTE_APPLICATION_T404_CONTROL_WIN_RUNNER_20260927.md | SUPPRIMER | Tâche T404 terminée, note ponctuelle | statut tâches: T404=✅
DOC/WFLOW/TASKS/T386_ROTATION_PHASE_POWERCUTOFF/RAPPORT_P1_T386_TESTS_ROUGES_20260922.md | GARDER(DOC/WFLOW/TASKS/T386_ROTATION_PHASE_POWERCUTOFF/) | T386 ouverte ⬜ | statut tâches: T386=⬜
DOC/WFLOW/REX/REX_Harnais_StruCpp_InOut_Trace_20260828.md | A_VERIFIER | REX transverse, pas de tâche citée | statut tâches: -
DOC/WFLOW/REX/REX_Orchestration_Modeles_20260922.md | A_VERIFIER | REX transverse, pas de tâche citée | statut tâches: -
DOC/WFLOW/REX/REX_PRG06_Import_Error_20260804.md | A_VERIFIER | REX transverse, pas de tâche citée | statut tâches: -
DOC/WFLOW/TASKS/T306_ROTATION_PHASE/REX_T306_PHASE0_VERIFICATION_ROTATION_PHASE_20260922.md | GARDER(DOC/WFLOW/TASKS/T306_ROTATION_PHASE/) | T306 ouverte ⬜ | statut tâches: T306=⬜
DOC/WFLOW/TEMPLATE/TEMPLATE_REX.md | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/SESSION_DIRTY_ALIASES.json | SUPPRIMER | Journal de session temporaire | statut tâches: -
DOC/WFLOW/SESSION_RENAME_AUDIT.log | SUPPRIMER | Journal de session temporaire | statut tâches: -
DOC/WFLOW/TASKS.yaml | GARDER(DOC/WFLOW/) | Catalogue de tâches actif | statut tâches: -
DOC/WFLOW/TASKS/T000-AGY02_GEMINI_4_HYDRO_CHALLENGE_SIMU_M3/README.md | SUPPRIMER | tâche T000-A absente catalogue `?`, dossier provisoire | statut tâches: T000-A=?
DOC/WFLOW/TASKS/T000_CHALLENGE_M3_SIMULATION/README.md | SUPPRIMER | tâche T000 absente catalogue `?`, dossier provisoire | statut tâches: -
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T000_ORCHESTRATION_MULTI_TACHES_BRIEF_T429_TORC_HORS_CATALOGUE_20261205_v0.1.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, gelé mais ouvert | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T000_ORCHESTRATION_MULTI_TACHES/T000_ORCHESTRATION_MULTI_TACHES_FICHE_STANDARD_TORC_20261205_v0.2.md | A_VERIFIER | T000 absent catalogue, fiche standard transverse | statut tâches: -
DOC/WFLOW/TASKS/T000_ORCHESTRATION_MULTI_TACHES/T000_ORCHESTRATION_MULTI_TACHES_PLAN_20261113_v1.0.md | A_VERIFIER | T000 absent, plan orchestration référence transverse | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/BESOINS_VS_REALITE_WORKFLOW.md | A_VERIFIER | T000 absent, doc workflow transverse utile | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/BRIEF_CDX02_RENAME_CUSTOM_TITLE_20261114_v1.0.md | SUPPRIMER | T000 absent, brief ponctuel session close | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/MESSAGERIE_INTER_AGENTS_v1.0.md | A_VERIFIER | T000 absent, doc référence messagerie transverse | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/PLAN_TESTS_MESSAGERIE_20261114_v1.0.md | A_VERIFIER | T000 absent, plan tests référence transverse | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/POLITIQUE_ALERTES_SUPERVISEUR.md | A_VERIFIER | T000 absent, politique superviseur gelé | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/PROCEDURE_REDEMARRAGE_SUPERVISEUR.md | A_VERIFIER | T000 absent, procédure dépannage machine utile | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/PROCEDURE_SESSIONS_SECOURS.md | A_VERIFIER | T000 absent, procédure référence transverse | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/PROMPT_ORCHESTRATEUR_PROJET.md | SUPPRIMER | T000 absent, prompt ponctuel | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/T000_SESSION_NAMING_CHALLENGE_CONNECT_20261113.md | SUPPRIMER | T000 absent, challenge ponctuel clos | statut tâches: -
DOC/WFLOW/TASKS/T000_SESSION_NAMING/T000_SESSION_NAMING_CONTRAT_20261113_v1.0.yaml | A_VERIFIER | T000 absent, contrat référence peut-être utile | statut tâches: -
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/ARCHIVES/SUPERSEDES_20261118_REFONTE_HOMING/README_ARCHIVAGE_20261118.md | SUPPRIMER | T377 ouvert mais archive supplantée, README obsolète | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/ARCHIVES/SUPERSEDES_20261118_REFONTE_HOMING/T377_BRIEF_IMPLEMENTATION_DIFF_20261118_v1.0.md | SUPPRIMER | Archive supplantée par refonte 2026-11-18 | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/ARCHIVES/SUPERSEDES_20261118_REFONTE_HOMING/T377_BROUILLON_ST_DIFF_20261116_v0.1.md | SUPPRIMER | Archive supplantée, brouillon obsolète | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/ARCHIVES/SUPERSEDES_20261118_REFONTE_HOMING/T377_ECHANGE_AGENT_TERRAIN_20261116_v1.0.md | SUPPRIMER | Archive supplantée par refonte | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/ARCHIVES/SUPERSEDES_20261118_REFONTE_HOMING/T377_INFO_AGENT_TERRAIN_20261116_v0.1.md | SUPPRIMER | Archive supplantée, message ponctuel | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/ARCHIVES/SUPERSEDES_20261118_REFONTE_HOMING/T377_RAPPORT_TRANSMISSION_20261116_v1.0.md | SUPPRIMER | Archive supplantée, rapport ponctuel | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/ARCHIVES/SUPERSEDES_20261118_REFONTE_HOMING/T377_SEQUENCE_GRAFCET_20261116_v0.1.md | SUPPRIMER | Archive supplantée par refonte grafcet | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/CONTRACTS/TASK_CONTRACT_T377_HOMING_MANUEL_SANS_CONTACT_TOP.yaml | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, contrat actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/PLAN_TASK_v1.0.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, plan actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/PREUVES/T377_WORKFLOW_ETUDE_20261114.json | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, preuve workflow | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377B_PRECADRAGE_DIFF_POUR_TORC_20261118_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, pré-cadrage actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_ARBITRAGE_ERGONOMIE_20261116_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, arbitrage actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_ARBITRAGE_IN_OUT_20261117_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, arbitrage actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_CHALLENGE_INPUT_20261116_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, challenge actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_CHALLENGE_REDMODEL_A_20261116.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, challenge actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_CHALLENGE_REDMODEL_B_20261116.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, challenge actif | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_CONTRAT_REVISION_v1.1_CANDIDAT.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, révision contrat candidate | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_ETUDE_BOOT_PERTE_CODEUR_20261117_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, étude liée | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_NOTES_ETUDE_20261114_v1.0.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, notes étude | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_PREPA_DIFF_ET_CADRAGE_20261116_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, préparation active | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVIEW_COMMIT_6956366B_20261118_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, revue commit | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVIEW_ERGONOMIE_DEEPSEEK_20261116.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, revue active | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVIEW_ERGONOMIE_GLM_20261116.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, revue active | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVIEW_ERGONOMIE_INPUT_20261116_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, revue active | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVIEW_IN_OUT_DEEPSEEK_20261117.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, revue active | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVIEW_IN_OUT_GLM_20261117.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, revue active | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVIEW_IN_OUT_INPUT_20261117_v0.1.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours, revue active | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_REVUE_PLAN_20261114_v1.0.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/T377_SOLUTIONS_ETUDE_20261114_v1.0.md | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/ETUDE_INTERMEDIAIRE/T417-C_CARTOGRAPHIE_M3_REGISTRE_HYPOTHESES_20261113_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/ETUDE_INTERMEDIAIRE/T417-C_CHALLENGE_HYPOTHESES_20261113_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/ETUDE_INTERMEDIAIRE/T417-C_DOSSIER_DECISION_A_B_SECOURS_20261115_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/ETUDE_INTERMEDIAIRE/T417-C_ETUDE_BUREAU_ETUDES_M3_20261115_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/ETUDE_INTERMEDIAIRE/T417-C_HISTORIQUE_TRIE_ECHANTILLON_20261113_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/ETUDE_INTERMEDIAIRE/T417-C_ORACLES_EXPERTS_PHASE2_20261113_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_EXPERT_1_OPERATEUR_DRAGUE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_EXPERT_2_MAINTENANCE_SITE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_EXPERT_3_SECURITE_AUTO.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M0_ARCH_REVIEW_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M1_AGENT1_CHAINE_M3.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M1_AGENT2_REDTEAM_M3.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M1_AGENT3_CYCLE_T417F.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, T417 en pause | statut tâches: T417-C=⏳,T417=⏸️
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M1_AGENT4_AX1_ET_MAINT_N2.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M1_AGENT5_TRACE_ET_SIMU.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M4_DIFF_GRAFCET_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M4_DIFF_WIRING_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_M4_WIRING_COMPACT_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_MAINT_N2_AGENT1_DEEPSEEK.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/PROMPT_MAINT_N2_AGENT2_GLM.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_EXPERT_1_OPERATEUR_DRAGUE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_EXPERT_2_MAINTENANCE_SITE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_EXPERT_3_SECURITE_AUTO.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_M1_AGENT1_CHAINE_M3.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_M1_AGENT2_REDTEAM_M3.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_M1_AGENT3_CYCLE_T417F.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, T417 en pause | statut tâches: T417-C=⏳,T417=⏸️
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_M1_AGENT4_AX1_ET_MAINT_N2.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_M1_AGENT5_TRACE_ET_SIMU.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_MAINT_N2_AGENT1_DEEPSEEK.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/RESULT_MAINT_N2_AGENT2_GLM.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/SUMMARY_3_TRACES_20261116.txt | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/TRACE_20261116_AGENT1_DEEPSEEK.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/TRACE_20261116_AGENT2_GLM.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/run_m1_5_agents.py | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/OLLAMA_EXPERTS/run_maint_n2_agents.py | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PREPA_CODE/BRIEF_COORDINATEURS_PARALLELES.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PREPA_CODE/PREPA_ST_T417-D_SIMU.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, T417-D à faire | statut tâches: T417-C=⏳,T417-D=⬜
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PREPA_CODE/PREPA_ST_T417-E_SECU_M3.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, T417-E à faire | statut tâches: T417-C=⏳,T417-E=⬜
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PREPA_CODE/PREPA_ST_T417-F_CYCLE_TREMIE_AUTO.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-F ouvert, préparation ST | statut tâches: T417-C=⏳,T417-F=⬜
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PREPA_CODE/TRACE_VARS_SUIVI_97.txt | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, trace suivi | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PREPA_CODE/generate_trace_m3_echelle.py | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, script génération | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PROMPT_OLLAMA_1_TRI_HISTORIQUE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, prompt mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PROMPT_OLLAMA_2_AUDIT_CHAINE_AUTOMATE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, prompt mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PROMPT_OLLAMA_3_AUDIT_SIMU_PHYSIQUE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, prompt mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PROMPT_OLLAMA_4_ORACLES_EXPERTS.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, prompt mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PROMPT_OLLAMA_5_CHALLENGE_ORACLES.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, prompt mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/PROMPT_OLLAMA_6_CHALLENGE_HYPOTHESES.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, prompt mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/RESULT_OLLAMA_1_TRI_HISTORIQUE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, résultat mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/RESULT_OLLAMA_2_AUDIT_CHAINE_AUTOMATE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, résultat mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/RESULT_OLLAMA_3_AUDIT_SIMU_PHYSIQUE.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, résultat mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/RESULT_OLLAMA_5_CHALLENGE_ORACLES.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, résultat mission | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/ARCHIVES/build_phase1_prompts.py | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, script build | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/CONTRACTS/T417-C_Challenge_diagnostic_simulation_M3_depassement_butee_petite_vitesse_PLAN_20261118_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, plan contrat | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/CONTRACTS/TASK_CONTRACT_T417-C.yaml | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, contrat | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/CONTRACTS/TASK_CONTRACT_T417-C_HOMING_C4.yaml | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, contrat homing | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/CONTRACTS/TASK_CONTRACT_T417-D.yaml | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-D ouvert, contrat | statut tâches: T417-C=⏳,T417-D=⬜
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/CONTRACTS/TASK_CONTRACT_T417-E.yaml | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-E ouvert, contrat | statut tâches: T417-C=⏳,T417-E=⬜
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/CONTRACTS/TASK_CONTRACT_T417-F.yaml | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-F ouvert, contrat | statut tâches: T417-C=⏳,T417-F=⬜
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/GUIDE_TERRAIN_MES_M3_ET_CHANTIERS_20261116.md | A_VERIFIER | Guide MES terrain, règle 5 registre MES | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/NOTE_MISE_A_JOUR_CODE_20261116.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, note mise à jour | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/PREUVES/HOMING_C4/M0_REVUE_DEEPSEEK_V41.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, preuve revue | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/PREUVES/HOMING_C4/M0_REVUE_GLM_53.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, preuve revue | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/PREUVES/HOMING_C4/M4_REVUE_GRAFCET_DEEPSEEK_V41.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, preuve revue | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/PREUVES/HOMING_C4/M4_REVUE_GRAFCET_GLM_53.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, preuve revue | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/PREUVES/HOMING_C4/M4_REVUE_WIRING_DEEPSEEK_V41.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, preuve revue | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/PREUVES/HOMING_C4/M4_REVUE_WIRING_GLM_53.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, preuve revue | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/PREUVES/T417-C_PREUVES_EXECUTION_20261115.txt | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, preuves exécution | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/RAPPORT_FAISABILITE_COMPARATIVE_T417-D_E_F.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C/D ouverts, rapport faisabilité | statut tâches: T417-C=⏳,T417-D=⬜
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/README.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, README | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/T417-C_Challenge_diagnostic_simulation_M3_depassement_butee_petite_vitesse_PLAN_20261115_v1.0.md | SUPPRIMER | Version antérieure v1.0, v1.0 du 18 conservée | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/T417-C_SYNTHESE_ETUDE_M3_20261115_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417-C_CHALLENGE_SIMU_M3/) | T417-C en cours, synthèse étude | statut tâches: T417-C=⏳
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/ARCHIVES/T427_WORKFLOW_AGENTS_CONTRAT_T426_ORIGINE_20261101_v1.0.yaml | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T426/T427 en pause, contrat origine | statut tâches: T427=⏸️,T426=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/ARCHIVES/T427_WORKFLOW_AGENTS_CONTRAT_T427_ORIGINE_20261104_v1.0.yaml | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, contrat origine | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/ARCHIVES/T427_WORKFLOW_AGENTS_NOTE_T427_ORIGINE_20261104_v1.0.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, note origine | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261110_SESSION_FUSION_T426_T427/CHALLENGE_FUSION_RAPPORT.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T426/T427 en pause, preuve fusion | statut tâches: T427=⏸️,T426=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261110_SESSION_RANGEMENT_ETUDES/TABLE_ANCIEN_NOUVEAU_ETUDES_20261110.csv | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve rangement | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261110_SESSION_RANGEMENT_ORCHESTRATION_RAPPORTS/TABLE_ANCIEN_NOUVEAU_ORCHESTRATION_RAPPORTS_20261110.csv | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve rangement | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/BINOME_HISTORIQUE/A.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve collège | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/BINOME_HISTORIQUE/A_REPONSE.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/BINOME_HISTORIQUE/B.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, prompt de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/BINOME_HISTORIQUE/B_REPONSE.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/DOSSIER.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, dossier de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E1_SAFETY.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E1_SAFETY_REPONSE.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E2_REDTEAM.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E2_REDTEAM_REPONSE.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E3_COUT.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E3_COUT_REPONSE.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E4_COMPARATIF.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261113_SESSION_COLLEGE_WORKFLOW/E4_COMPARATIF_REPONSE.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261115_ECHANGES_CHALLENGE/AGENT_A_COUVERTURE.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261115_ECHANGES_CHALLENGE/AGENT_B_REDTEAM.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261115_ECHANGES_CHALLENGE/AGENT_C_VERIFICATION_V02.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, preuve de session | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/PREUVES/20261115_P1_GARDE/P1_garde.patch | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, patch de preuve | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_MATRICE_ROLES_DROITS_20261117_v0.1.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, document de travail | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_POINT_RELAIS_PILOTAGE_MULTI_PC_20261129_v0.1.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, document de travail | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_CONTRAT_WORKFLOW_ET_FUSION_T426_20261110_v1.0.yaml | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T426/T427 en pause, contrat de référence | statut tâches: T427=⏸️,T426=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_ECHANGES_ET_CAS_LIMITES_20261115_v0.1.md | SUPPRIMER | version obsolète, v0.3 conservée | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_ECHANGES_ET_CAS_LIMITES_20261115_v0.2.md | SUPPRIMER | version obsolète, v0.3 conservée | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_ECHANGES_ET_CAS_LIMITES_20261115_v0.3.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, version la plus haute | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_FICHE_REGLES_IMMUABLES_20261114_v1.0.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, fiche de règles | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_NOTICE_ORCHESTRATEUR_20261114_v0.1.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, notice de travail | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_PLAN_20261110_v1.0.md | A_VERIFIER | R3/R7 remplacé par plan T427 v2.0 (brouillon) mais encore cité dans AGENTS.md -> garder jusqu'à validation v2.0 | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_WORKFLOW_AGENTS_PROPOSITION_P1_GARDE_20261115_v0.1.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, proposition de travail | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/TASK_NOTE_T427_WORKFLOW_SKILL_ET_CONTRAT_ETENDU.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause, note compagnon | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_PROMPT_CHALLENGE_A_DEEPSEEK_20261109_v1.0.md | A_VERIFIER | T429 gelé, prompt ponctuel archivé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_PROMPT_CHALLENGE_B_GLM_20261109_v1.0.md | A_VERIFIER | T429 gelé, prompt ponctuel archivé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_PROMPT_CHALLENGE_C_DEEPSEEK_20261109_v1.0.md | A_VERIFIER | T429 gelé, prompt ponctuel archivé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_PROMPT_CHALLENGE_ERGONOMIE_20261110_v1.0.md | A_VERIFIER | T429 gelé, prompt ponctuel archivé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_PROMPT_CHALLENGE_FINAL_PLAN_20261109_v1.0.md | A_VERIFIER | T429 gelé, prompt ponctuel archivé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_PROMPT_REVUE_FINALE_20261109_v1.0.md | A_VERIFIER | T429 gelé, prompt ponctuel archivé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_PROMPT_REVUE_FINALE_CONVERGENCE_20261109_v1.0.md | A_VERIFIER | T429 gelé, prompt ponctuel archivé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_CHALLENGE_A_DEEPSEEK_20261109_v1.0.md | A_VERIFIER | T429 gelé, revue archivée à confirmer | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_CHALLENGE_B_GLM_20261109_v1.0.md | A_VERIFIER | T429 gelé, revue archivée à confirmer | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_CHALLENGE_C_DEEPSEEK_20261109_v1.0.md | A_VERIFIER | T429 gelé, revue archivée à confirmer | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_CHALLENGE_ERGONOMIE_DEEPSEEK_20261110_v1.0.md | A_VERIFIER | T429 gelé, revue archivée à confirmer | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_CHALLENGE_FINAL_PLAN_20261109_v1.0.md | A_VERIFIER | T429 gelé, revue archivée à confirmer | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_FINALE_AGENT_A_20261109_v1.0.md | A_VERIFIER | T429 gelé, revue archivée à confirmer | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_FINALE_AGENT_B_20261109_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, revue finale | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_FINALE_DEEPSEEK_20261109_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, contre-revue | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_FINALE_GLM_20261109_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, verdict clôture | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/ARCHIVES/T429_REVUE_LOT2_CODEX_20261109_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, review lot 2 | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/CONTRACTS/T429_AGENT_SUPERVISOR_CONTRAT_LOT1_FRONTEND_CLAUDE_20261109_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, contrat lot 1 | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/CONTRACTS/T429_AGENT_SUPERVISOR_CONTRAT_LOT2_BACKEND_CODEX_20261109_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, contrat lot 2 | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/GO_T429_20261115_ecriture-volontaire.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, GO associé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/SESSION_INFO.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve session | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_CAMPAGNE_FR_AB_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve campagne | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_CAMPAGNE_FR_AB_FINAL_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve finale | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_CAMPAGNE_FR_B2_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve campagne B2 | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_CYCLE_MODELE_REEL_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve cycle | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_DSH_LECTURE_REELLE_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve lecture | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_NOTIFICATION_E2E_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve notification | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_PLATEFORMES_REEL_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve plateformes | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261109_SESSION_QUALIF_INITIALE/T429_PREUVE_RECETTE_F1_REEL_20261109_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve recette | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261110_SESSION_LOT2_CODEX/SESSION_INFO.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve session | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261110_SESSION_LOT2_CODEX/T429_PREUVE_LOT2_BASELINE_20261110_v1.0.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve baseline | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261110_SESSION_LOT2_CODEX/T429_PREUVE_LOT2_DIFF_20261110_v1.0.diff | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve diff | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261110_SESSION_LOT2_CODEX/T429_PREUVE_LOT2_GUARD_20261110_v1.0.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve guard | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261110_SESSION_LOT2_CODEX/T429_PREUVE_LOT2_REGRESSIONS_20261109_v1.0.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve régressions | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261110_SESSION_LOT2_CODEX/T429_PREUVE_LOT2_TTL_REEL_20261110_v1.0.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve TTL | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261111_SESSION_ERGONOMIE_STREAM/T429_PROMPT_CHALLENGE_B_QWEN_20261111_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, prompt challenge | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261111_SESSION_ERGONOMIE_STREAM/T429_REVUE_CHALLENGE_B_QWEN_20261111_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, revue challenge | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261112_SESSION_AUTO_RESUME_CHALLENGE/T429_REVUE_CHALLENGER_AUTO_RESUME_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, revue challenger | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261114_SESSION_SPECIALIST/T429_REVUE_HMI_20261114_173735_v1.0.yaml | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, revue HMI | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261115_SESSION_T429_MMX01_DIFF/T429_PREUVE_DIFF_CONSOLIDE_20261115_v1.0.diff | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve diff consolidé | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/npm_test_plugin_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve test plugin | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_E1_E4_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve pytest | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_E4_M12_M19_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve pytest | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_cibles_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve pytest cibles | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_cibles_20261129b.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve pytest cibles b | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_regressions_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve régressions | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_regressions_20261129b.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve régressions b | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_regressions_20261129c.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve régressions c | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_regressions_20261129d.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve régressions d | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/pytest_revue_E1_E4_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve revue pytest | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/test_ui_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve test UI | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_BASELINE/ui_layout_check_20261129.txt | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve layout UI | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_TRACES_R29/INTERSESSION_20261116_RECU_T432_FICHE_STRUCTUREE.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T432 à faire, reçu intersession | statut tâches: T429=⏳,T432=⬜
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_TRACES_R29/R29_INVENTAIRE_PROBLEMES_20261116.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, preuve liée | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/PREUVES/20261129_E0_TRACES_R29/R29_JOURNAL_ACTIONS_20261116.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, journal de preuve | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_CONTRAT_FIABILISATION_20261109_v1.0.yaml | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, contrat de tâche | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_DOSSIER_PREUVES_AUDIT_20261109_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, dossier de preuves | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_NOTE_WORKFLOW_POINT_ENTREE_20261113_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, note de travail | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_PLAN_20261113_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, plan de tâche | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_RAPPORT_LOT2_CODEX_20261110_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, rapport de lot | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_RAPPORT_SESSION_20261113.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, rapport de session | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_POSES_HUMAINES_20261129_v0.1.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, poses restantes | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/ARCHIVES/T430_TASK_20261115_v1.0.md | SUPPRIMER | version antérieure, v1.1 conservée | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/ARCHIVES/T430_TASK_PLAN_20261115_v1.1.md | SUPPRIMER | version antérieure, v1.2 conservée | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/CONTRACTS/T430_CONTRACT_ORGANISATION_DOCUMENTAIRE_20261110_v1.0.yaml | SUPPRIMER | version antérieure, v1.1 conservée | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/CONTRACTS/T430_CONTRACT_ORGANISATION_DOCUMENTAIRE_20261115_v1.1.yaml | GARDER(DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/) | T430 en cours, contrat version haute | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/PREUVES/T430_PREUVE_STRUCTURE_RACINE_20261116_v1.0.md | GARDER(DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/) | T430 en cours, preuve | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/T430_TASK_20261116_v1.1.md | GARDER(DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/) | T430 en cours, fiche version haute | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/T430_TASK_PLAN_20261116_v1.2.md | GARDER(DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/) | T430 en cours, plan version haute | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/T430_TASK_STUDY_DOCUMENT_20261115_v1.0.md | GARDER(DOC/WFLOW/TASKS/T430_ORGANISATION_DOCUMENTAIRE/) | T430 en cours, étude | statut tâches: T430=⏳
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_ANALYSE_A_DEEPSEEK_v1.0.md | SUPPRIMER | R3 version antérieure vide, v1.1 conservée | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_ANALYSE_A_DEEPSEEK_v1.1.md | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_ANALYSE_B_DEEPSEEK_v1.0.md | SUPPRIMER | R3 version antérieure vide, v1.1 conservée | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_ANALYSE_B_DEEPSEEK_v1.1.md | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_APPEL_A_v1.1.json | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_APPEL_B_v1.1.json | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_CONTROLE_CONTRAT_v1.0.txt | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_ETAT_GIT_CONTROLE_v1.0.json | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_MANIFESTE_CORPUS_v1.0.json | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_PROMPT_ANALYSE_A_v1.0.md | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/PREUVES/20261112_ANALYSES/T431_PROMPT_ANALYSE_B_v1.0.md | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T431_AGENT_SUPERVISOR_AUDITS_ASYNCHRONES/T431_PLAN_AUDITS_MEMOIRE_SPECIALISTES_v1.0.md | A_VERIFIER | R7 T431 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T431=⬜
DOC/WFLOW/TASKS/T432/CONTRACTS/TASK_CONTRACT_T432_COMMANDS_MULTI_CLI.yaml | A_VERIFIER | R7 T432 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T432=⬜
DOC/WFLOW/TASKS/T432/PREUVES/20261116_SESSION_CHALLENGE/T432_CHALLENGE_20261116_023731_v1.0.yaml | A_VERIFIER | R7 T432 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T432=⬜
DOC/WFLOW/TASKS/T432/T432_INDEX_ROUTAGE_PATCH_20261116_v1.0.md | A_VERIFIER | R7 T432 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T432=⬜
DOC/WFLOW/TASKS/T432/T432_M1_RELEVE_CLI_20261116_v1.0.md | A_VERIFIER | R7 T432 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T432=⬜
DOC/WFLOW/TASKS/T432/T432_REPRISE_URGENCES_20261118.md | A_VERIFIER | R7 T432 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T432=⬜
DOC/WFLOW/TASKS/T433_AGENTS_VPS_PAPERCLIP/CONTRACTS/T433_AGENTS_VPS_PAPERCLIP_CONTRACT.yaml | SUPPRIMER | R1 T433 supprimée du catalogue TASKS.yaml (Paperclip arrêté) | statut tâches: T433=?
DOC/WFLOW/TASKS/TXXX/TXXX_CONTRAT_AAAAMMJJ_v1.0.yaml | A_VERIFIER | gabarit de tâche, référence transverse à confirmer | statut tâches: -
DOC/WFLOW/TASKS/TXXX/TXXX_TASK_PLAN_AAAAMMJJ_v1.0.md | A_VERIFIER | gabarit de tâche, référence transverse à confirmer | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T108_DESIGN_INTERLOCK_TREMIE_v0.1.md | SUPPRIMER | T108 absent catalogue, doc design obsolète | statut tâches: T108=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T110_CLARIFICATION_DRIVE_STATUS_WORD_v0.1.md | SUPPRIMER | T110 absent catalogue, clarification obsolète | statut tâches: T110=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T126_DESIGN_MSG_DESCENTE_INTERDITE_v0.1.md | SUPPRIMER | T126 absent catalogue, design obsolète | statut tâches: T126=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T129_DESIGN_RAQUETTE_TRANSLATION_M3_v0.1.md | A_VERIFIER | fiche dépannage machine potentiellement transverse | statut tâches: T129=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T144B_DESIGN_INTERFACES_PRG06_v0.1.md | SUPPRIMER | T144 absent catalogue, design obsolète | statut tâches: T144=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T144_DESIGN_ASSAINIR_PRG06_v0.1.md | SUPPRIMER | T144 absent catalogue, design obsolète | statut tâches: T144=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T146_DECISIONS_ARBITRAGE_ISO13849.md | A_VERIFIER | décision ISO 13849, référence transverse possible | statut tâches: T146=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T146_PLAN_HOMING_ARBITRAGE_INTERLOCKS.md | SUPPRIMER | T146 terminée, plan de tâche obsolète | statut tâches: T146=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T148_DESIGN_FBFSTATUS_RESET_MAINTENU_v0.2.md | SUPPRIMER | T148 absent catalogue, design obsolète | statut tâches: T148=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T154_DONNEES_COUVERTURE_AF_TC_CI_20260829.csv | SUPPRIMER | T154 absent, données générées obsolètes | statut tâches: T154=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T154_MATRICE_TRACABILITE_AF_20260829.yaml | SUPPRIMER | T154 absent, matrice générée obsolète | statut tâches: T154=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T154_RAPPORT_COUVERTURE_AF_TC_CI_20260829.md | SUPPRIMER | T154 absent, rapport généré obsolète | statut tâches: T154=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T154_export_coverage_csv.py | SUPPRIMER | T154 absent, script génération obsolète | statut tâches: T154=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T154_generate_af_ci_report.py | SUPPRIMER | T154 absent, script génération obsolète | statut tâches: T154=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T154_test_generate_af_ci_report.py | SUPPRIMER | T154 absent, test script obsolète | statut tâches: T154=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T164-4_QUESTIONS.md | SUPPRIMER | T164 absent, questions ponctuelles obsolètes | statut tâches: T164=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T172_PROPOSITION_WT3_TRANSITION_X13_X2_20260828.md | SUPPRIMER | T172 absent, proposition obsolète | statut tâches: T172=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T173_RAPPORT_WT3_BANC_SIMULATION_20260828.md | SUPPRIMER | T173 absent, rapport session obsolète | statut tâches: T173=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T173_REVUE_WT3_BANC_SIMULATION_20260828.md | SUPPRIMER | T173 absent, revue session obsolète | statut tâches: T173=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T175-01_CADRAGE_M2_SLIP_SAFETY.md | SUPPRIMER | T175 absent, cadrage obsolète | statut tâches: T175=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T175-01_CHALLENGE_T175-02_SAFETY_M2_BENNE.md | SUPPRIMER | T175 absent, challenge obsolète | statut tâches: T175=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T175-prompt-execution-ecarts-treuils.md | SUPPRIMER | T175 absent, prompt ponctuel obsolète | statut tâches: T175=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T175_DECISIONS_C0_VISA_HUMAIN.md | SUPPRIMER | T175 absent, visas obsolètes | statut tâches: T175=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181-00_SPEC_HARNAIS_INTEGRATION_TREUIL_v0.1.md | SUPPRIMER | T181 absent, spec obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181-00b-prompt-calibration-vecteurs.md | SUPPRIMER | T181 absent, prompt ponctuel obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181-01_DESIGN_PROTOCOLE_3BIS_v0.1.md | SUPPRIMER | T181 absent, design obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181-06_CADRAGE_DRIVEREQUEST.md | SUPPRIMER | T181 absent, cadrage obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181-11_CADRAGE_MATRICE_MAINT.md | A_VERIFIER | matrice maintenance machine, référence transverse possible | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_BILAN_LOT_1_20260831.md | SUPPRIMER | T181 absent, bilan session obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_BILAN_LOT_2_20260831.md | SUPPRIMER | T181 absent, bilan session obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_BILAN_LOT_3_20260831.md | SUPPRIMER | T181 absent, bilan session obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_PLAN_ESSAIS_IMPORT_ROLLBACK_v0.1.md | SUPPRIMER | T181 absent, plan essais obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_PLAN_GEL_TREUIL_CONSOLIDE.md | SUPPRIMER | T181 absent, version consolidée obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_PLAN_GEL_TREUIL_v0.1.md | SUPPRIMER | T181 absent, version antérieure obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_PROPOSITION_BLOC_CATALOGUE_TACHES.yaml | SUPPRIMER | T181 absent, proposition catalogue obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_REVUE_B2_CHALLENGE_3.md | SUPPRIMER | T181 absent, revue obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_REVUE_B4_INDEPENDANTE.md | SUPPRIMER | T181 absent, revue obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_REVUE_B5_PHASE_0_CONTACTEURS.md | SUPPRIMER | T181 absent, revue obsolète | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T181_SPEC_INTERFACE_TREUIL_CIBLE_AF10.md | A_VERIFIER | spec interface treuil, référence transverse possible | statut tâches: T181=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T192_PLAN_CORRECTIONS_SAFETY_CYCLES_RELIQUATS.md | SUPPRIMER | T192 absent, plan corrections obsolète | statut tâches: T192=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T194_PLAN_OPTIMISATIONS_INTERFACES.md | SUPPRIMER | T194 absent catalogue, plan obsolète | statut tâches: T194=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T196_NOTE_ETAT_BENNE_20260831.md | SUPPRIMER | T196 absent catalogue, note close | statut tâches: T196=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T197_DIAGNOSTIC_LIMITE_LEGALE_BYPASS_SIMULATION_20260831.md | SUPPRIMER | T197 absent catalogue, diagnostic clos | statut tâches: T197=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T202E_DESIGN_QUALIFICATION_FOND_SEMIAUTO_v0.1.md | SUPPRIMER | T202 absent catalogue, note close | statut tâches: T202=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T202_DECISION_ARCHITECTURE_CYCLE.md | SUPPRIMER | T202 absent catalogue, décision close | statut tâches: T202=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T204_PLAN_APPLICATION_PERMIS_M3.md | SUPPRIMER | T204 absent catalogue, plan obsolète | statut tâches: T204=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T210_DESIGN_DECOUPLAGE_CONCORDANCE_CONTACTEURS_v0.1.md | SUPPRIMER | T210 terminée, design clos | statut tâches: T210=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T212_PLAN_SECURITE_KOBOLD_HORS_CYCLE.md | SUPPRIMER | T212 abandonnée | statut tâches: T212=❌
DOC/WFLOW/TASKS/T213_DIAGNOSTIC_HOMING_M2/T213_PLAN_DIAGNOSTIC_HOMING_M2.md | GARDER(DOC/WFLOW/TASKS/T213_DIAGNOSTIC_HOMING_M2/) | T213 à faire | statut tâches: T213=⬜
DOC/WFLOW/TASKS/T218_BLOCAGE_MODE/T218_PLAN_T220_DIAGNOSTIC_ALARMES.md | GARDER(DOC/WFLOW/TASKS/T218_BLOCAGE_MODE/) | T218 et T220 à faire | statut tâches: T218=⬜,T220=⬜
DOC/WFLOW/TASKS/T224_ARMINGPERMIT_COHERENT/T224_DIAGNOSTIC_ARMINGPERMIT_20260921.md | GARDER(DOC/WFLOW/TASKS/T224_ARMINGPERMIT_COHERENT/) | T224 à faire | statut tâches: T224=⬜
DOC/WFLOW/TASKS/T229_FB_CYCLE_STEP_CONFIG/T229_DESIGN_ETAPES_FB_CYCLE.md | GARDER(DOC/WFLOW/TASKS/T229_FB_CYCLE_STEP_CONFIG/) | T229 à faire | statut tâches: T229=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T260_ETUDE_STEP_PREVALIDATION_BENNE_HOMING.md | SUPPRIMER | T260 absent catalogue, étude close | statut tâches: T260=?
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/T262_CHALLENGE_PHASE_B_SEUIL_BENNE_20260921.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 à faire | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T287_BUTEES_ESCALADE_GRADUEE/T287_AUDIT_M3_COMMANDE_SANS_JOYSTICK_20260914.md | GARDER(DOC/WFLOW/TASKS/T287_BUTEES_ESCALADE_GRADUEE/) | T287 à faire | statut tâches: T287=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T299_TABLE_ECHANGE_IHM_COMPTEURS_20260920.md | SUPPRIMER | T299 terminée, table close | statut tâches: T299=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T300_AUDIT_TRACE_20260904_v1.0.md | SUPPRIMER | T300 terminée, audit clos | statut tâches: T300=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T300_CHALLENGE_PA_PLAN_SIMBENCH_M3_v1.0.md | SUPPRIMER | T300 terminée, challenge clos | statut tâches: T300=✅
DOC/WFLOW/TASKS/T314_OPENMODELICA_WINDOWS/T314_TRIAGE_LEGACY_TWINBENCH_20260917.md | GARDER(DOC/WFLOW/TASKS/T314_OPENMODELICA_WINDOWS/) | R2 tâche T314 ouverte (⏸️, TwinBench en pause et non abandonnée) | statut tâches: T314=⏸️
DOC/WFLOW/TASKS/T325_D18_INTERLOCK_DIRECTION/T325_CADRAGE_D18_INTERLOCK_DIRECTION_v1.0.md | GARDER(DOC/WFLOW/TASKS/T325_D18_INTERLOCK_DIRECTION/) | T325 à faire | statut tâches: T325=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T330_CADRAGE_INVARIANT_HAUT_v1.0.md | SUPPRIMER | T330 terminée, cadrage clos | statut tâches: T330=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T330_PLAN_C3_INVARIANT_HAUT_v1.0.md | SUPPRIMER | T330 terminée, plan clos | statut tâches: T330=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T332_AUDIT_HOOKS_CLAUDE_CODE_20260920.md | A_VERIFIER | R7 T332 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T332=⬜
DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/T334_ETUDE_UNIFICATION_ARRET_M3_MANUEL_CYCLE.md | GARDER(DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/) | T334 à faire | statut tâches: T334=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T336_CHALLENGE_HOMING_HYPOTHESE_MONTEE_20260920.md | SUPPRIMER | T336 terminée, challenge clos | statut tâches: T336=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T340_CHALLENGE_REFONTE_HOMING_20260920.md | SUPPRIMER | T340 abandonnée | statut tâches: T340=❌
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T345_PREUVE_L1_MECANISME_ARRET_AXE_20260921.md | SUPPRIMER | T345 terminée, preuve close | statut tâches: T345=✅
DOC/WFLOW/TASKS/T346_BORNE_RECUL/T346_DIAGNOSTIC_BORNE_RECUL_20260920.md | GARDER(DOC/WFLOW/TASKS/T346_BORNE_RECUL/) | T346 à faire | statut tâches: T346=⬜
DOC/WFLOW/TASKS/T347_DUREE_CYCLE_MIN_SEC/T347_TABLE_ECHANGE_IHM_DUREE_CYCLE_20260921.md | GARDER(DOC/WFLOW/TASKS/T347_DUREE_CYCLE_MIN_SEC/) | T347 à faire | statut tâches: T347=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_AUDIT_ALARMES_EXHAUSTIF_20260921.md | SUPPRIMER | T356 terminée, audit clos | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_AGGREGATION_ANYFAULT_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_BANDEAU_LIBELLES_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_CANDIDATS_DECLARATIONS_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_CAUSES_PRODUCTEURS_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_ERRORID_BITS_AD_HOC_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_QUALIFICATION_DEFAUTS_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_REFERENCES_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_DONNEES_ALARMES_UNIVERS_COMPLET_20260921.csv | SUPPRIMER | T356 terminée, données closes | statut tâches: T356=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T356_SYNTHESE_ALARMES_SCAN_20260921.json | SUPPRIMER | T356 terminée, synthèse close | statut tâches: T356=✅
DOC/WFLOW/TASKS/T358_FORCESTEP/T358_REVUE_FORCESTEP_20260921.md | GARDER(DOC/WFLOW/TASKS/T358_FORCESTEP/) | T358 à faire | statut tâches: T358=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T360_AUDIT_TRACE_RATIO_ESTIMATEUR_M3_20260921.md | SUPPRIMER | T360 terminée, audit ponctuel | statut tâches: T360=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T361_ANALYSE_RECALAGE_M3_OPTIONS_20260921.md | SUPPRIMER | T361 terminée, analyse ponctuelle | statut tâches: T361=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T364_AUDIT_HOMING_4_POINTS_20260921.md | A_VERIFIER | audit homing, référence machine transverse possible | statut tâches: T364=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T364_NOTE_PHASE4_DOC_ET_COHERENCE_CYCLE_AUTO.md | SUPPRIMER | T364 terminée, note ponctuelle | statut tâches: T364=✅
DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/T370_AUDIT_MATRICE_DISCORDANCES_20260922.md | GARDER(DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/) | T370 à faire | statut tâches: T370=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T371_CHALLENGE_FAUX_VERT_20260921.md | SUPPRIMER | T371 terminée, challenge ponctuel | statut tâches: T371=✅
DOC/WFLOW/TASKS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS_20260922.md | GARDER(DOC/WFLOW/TASKS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS/) | T374 à faire | statut tâches: T374=⬜
DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/T383_AMENDEMENT_GEL_GRAFCET_SEMIAUTO_20260922.md | GARDER(DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/) | T383 à faire | statut tâches: T383=⬜
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_BILAN_DYNAMIQUE_M3_ESSAIS_20261028.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T417_CONTRAT_MISE_A_JOUR_DYNAMIQUE_M3_20261028.yaml | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_PASSATION_SIMULATION_M3_20261028.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_PLAN_SIMULATION_M3_REALISTE_20261028.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T417_PREUVE_GATES_APRES_20261028.txt | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, preuve | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T417_PREUVE_GATES_AVANT_20261028.txt | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, preuve | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T417_PREUVE_LIAISON_APRES_20261028.txt | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, preuve | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T417_PREUVE_SCENARIOS_APRES_20261028.txt | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, preuve | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T417_PREUVE_SCENARIOS_AVANT_20261028.txt | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, preuve | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_REVUE_DYNAMIQUE_M3_DEEPSEEK_V4_1_20261028.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_SYNTHESE_EXPERTS_A_B_20261028.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T421-prompt-consultation-dynamique-treuils.md | SUPPRIMER | T421 terminée, prompt ponctuel | statut tâches: T421=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T421_PROPOSITION_DYNAMIQUE_TREUILS_DEEPSEEK.md | SUPPRIMER | T421 terminée, proposition ponctuelle | statut tâches: T421=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T421_PROPOSITION_DYNAMIQUE_TREUILS_GLM.md | SUPPRIMER | T421 terminée, proposition ponctuelle | statut tâches: T421=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T422_AUDIT_DEVICES_ALARMS_20261030.yaml | A_VERIFIER | audit devices/alarmes, référence transverse possible | statut tâches: T422=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T423_AUDIT_CONTRE_AUDIT_BANNIERES_IHM_20261031.md | SUPPRIMER | T423 terminée, contre-audit ponctuel | statut tâches: T423=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T423_AUDIT_PRE_MODIF_COHERENCE_20261030.md | SUPPRIMER | T423 terminée, audit ponctuel | statut tâches: T423=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T54_ETUDE_LATENCE_BOUCLE_v0.1.md | A_VERIFIER | statut tâche absent, étude latence | statut tâches: T54=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/T91_ETUDE_SEQUENCE_FREIN_PUISSANCE_v0.1.md | A_VERIFIER | statut tâche absent, étude frein/puissance | statut tâches: T91=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_29_CAS_LIMITES_SECURITE_AF_20260829.md | A_VERIFIER | statut absent, audit sécurité transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_CYCLES_A_20260831.md | A_VERIFIER | statut absent, audit cycles transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_CYCLES_B_20260831.md | A_VERIFIER | statut absent, contre-audit cycles transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_FB_BRAKE_BASELINE_M3_20260914.md | A_VERIFIER | statut absent, baseline FB_Brake | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_INTERFACES_A_20260831.md | A_VERIFIER | statut absent, audit interfaces transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_INTERFACES_B_20260831.md | A_VERIFIER | statut absent, contre-audit interfaces transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_ORGANISATION_DOC_WFLOW_20261109.md | A_VERIFIER | statut absent, audit organisation DOC/WFLOW | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_P3_TESTS_PROPOSITIONS_v1.0.md | A_VERIFIER | statut absent, audit tests transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_PERMITS_DIRECTIONNELS_20260901.md | A_VERIFIER | statut absent, audit permis transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_PRG04_PRG05_A_20260831.md | A_VERIFIER | statut absent, audit PRG04/PRG05 transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_PRG04_PRG05_B_20260831.md | A_VERIFIER | statut absent, contre-audit PRG04/PRG05 transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_PRG06_20260831.md | A_VERIFIER | statut absent, audit PRG06 transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_TACHES_CONTRATS_LIAISON_20260904.md | A_VERIFIER | statut absent, audit contrats/liaison transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AUDIT_TRIAGE_WINCH_INTEG_20260922.md | A_VERIFIER | audit CI, statut tâche inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_AVIS_EXPERT_OLLAMA_METHODOLOGIE_DEUX_ETAGES.md | A_VERIFIER | avis expert méthodologie, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_BASELINE_SEQUENCEURS_HOMING_CYCLE_20260903.md | A_VERIFIER | baseline séquenceurs, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_CORRESPONDANCE_RENOMMAGE_AUDITS_20261110.json | SUPPRIMER | artefact renommage, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DECISION_ENCODER_CFG_OWNERSHIP.md | A_VERIFIER | décision codeur, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DECISION_ENCODER_PRESET_TRANSACTION.md | A_VERIFIER | décision preset codeur, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DESIGN_BANDEAU_IHM_3_NIVEAUX_v0.1.md | A_VERIFIER | design IHM, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DESIGN_EMERGENCYSTOPOK_CONFIRMATION_TEMPORISEE_v0.2.md | A_VERIFIER | design T11, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DESIGN_FB_CYCLETIME_GARDE_FOU_WRAP_v0.1.md | A_VERIFIER | design T88, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DESIGN_PRG02_TABLE_FONCTIONS_AF_v0.2.md | A_VERIFIER | design table AF, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DESIGN_SEMI_AUTO_CYCLE_v0.1.md | A_VERIFIER | design semi-auto, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DESIGN_SYNCHRONISME_UNIQUE_4NIVEAUX_v0.2.md | A_VERIFIER | design T55, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_DIAGNOSTIC_CONTACTEURS_20260831.md | A_VERIFIER | diagnostic contacteurs, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_GEL_GRAFCET_HOMING_CYCLE_20260903.md | A_VERIFIER | gel grafcet, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_GEL_GRAFCET_SEMIAUTO_20260903.md | A_VERIFIER | gel grafcet, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_INDEX_AUDITS.md | A_VERIFIER | index audits, référence transverse possible | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_INVENTAIRE_DEFAUTS_BLOQUANTS_MES_20260903.md | A_VERIFIER | inventaire MES, règle 5 | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_MISE_EN_CONFORMITE_AF_QUESTIONS_v0.1.md | A_VERIFIER | questions AF, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_OPENMODELICA_SIMBENCH_MIGRATION_20260917.md | A_VERIFIER | audit migration, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_PLAN_ALARM_BANNER_20260820.md | A_VERIFIER | plan alarm banner, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_PLAN_MIGRATION_TABLES.md | A_VERIFIER | plan migration tables, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_PLAN_PERMITS_M3.md | A_VERIFIER | plan permits M3, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_PROPOSITION_CONTACTEURS_20260831.md | A_VERIFIER | proposition contacteurs, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_PROPOSITION_PRG02_CABLAGE_ARMING_PERMIT_v0.1.md | A_VERIFIER | proposition non validée, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_PROPOSITION_RENOMMAGE_APLATISSEMENT_AUDITS_20261110.md | SUPPRIMER | plan renommage appliqué, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_QUESTIONS_OUVERTES_PRG02_v0.1.md | A_VERIFIER | questions ouvertes, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_RAPPORT_RENOMMAGE_AUDITS_20261110.md | SUPPRIMER | rapport renommage appliqué, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_REORIENTATION_RUMOCA_OPENMODELICA_20260917.md | A_VERIFIER | décision réorientation, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_REVUE_PRG02_ACQUISITION_v0.1.md | A_VERIFIER | revue PRG02, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_REVUE_PRG02_HMI_TROUBLESHOOTING_v0.1.md | A_VERIFIER | revue HMI, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_RFC_METHODOLOGIE_2_ETAGES_ET_CHALLENGE_EXPERTS.md | A_VERIFIER | RFC méthodologie, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_SESSION_20260824_DECISIONS_EN_ATTENTE.md | SUPPRIMER | journal de session, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_TABLE_MIGRATION_VARIABLES_IHM.md | A_VERIFIER | table migration IHM, statut inconnu | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_TRIAGE_AUDITS_VS_TASKS_20261110.md | SUPPRIMER | triage audits, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_TRIAGE_DEEPSEEK_V41_LOT1_20261110.md | SUPPRIMER | triage ponctuel, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_TRIAGE_DEEPSEEK_V41_LOT2_20261110.md | SUPPRIMER | triage ponctuel, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/AUDITS/TXXX_TRIAGE_DEEPSEEK_V41_LOT3_20261110.md | SUPPRIMER | triage ponctuel, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T213_CONTRAT_DIAGNOSTIC_HOMING_M2.yaml | GARDER(DOC/WFLOW/TASKS/T213_DIAGNOSTIC_HOMING_M2/) | tâche T213 ouverte | statut tâches: T213=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T217_CONTRAT_LIAISON_SORTIES_VARIATEUR_M3.yaml | SUPPRIMER | tâche T217 terminée | statut tâches: T217=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T218_CONTRAT_BLOCAGE_MODE.yaml | GARDER(DOC/WFLOW/TASKS/T218_BLOCAGE_MODE/) | tâche T218 ouverte | statut tâches: T218=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T219_CONTRAT_HISTORIQUE_ALARMES.yaml | GARDER(DOC/WFLOW/TASKS/T219_HISTORIQUE_ALARMES/) | T219 ouverte ⬜ | statut tâches: T219=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T220_CONTRAT_ENRICHIR_BANDEAU.yaml | GARDER(DOC/WFLOW/TASKS/T220_ENRICHIR_BANDEAU/) | T220 ouverte ⬜ | statut tâches: T220=⬜
DOC/WFLOW/TASKS/T224_ARMINGPERMIT_COHERENT/T224_BRIEF_ARMINGPERMIT_COHERENT_V2_TRANSMISSION.md | GARDER(DOC/WFLOW/TASKS/T224_ARMINGPERMIT_COHERENT/) | T224 ouverte ⬜ | statut tâches: T224=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T224_CONTRAT_ARMINGPERMIT_ACTIONNEUR_PRET.yaml | GARDER(DOC/WFLOW/TASKS/T224_ARMINGPERMIT_COHERENT/) | T224 ouverte ⬜ | statut tâches: T224=⬜
DOC/WFLOW/TASKS/T224_ARMINGPERMIT_COHERENT/T224_PROCEDURE_TRACE_ARMINGPERMIT_10MS.md | GARDER(DOC/WFLOW/TASKS/T224_ARMINGPERMIT_COHERENT/) | T224 ouverte ⬜ | statut tâches: T224=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T225_CONTRAT_SYNCCONTACTOR_ESCALADE_PRG06.yaml | GARDER(DOC/WFLOW/TASKS/T225_SYNCCONTACTOR_ESCALADE/) | T225 ouverte ⬜ | statut tâches: T225=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T226_CONTRAT_REFONTE_HOMING_SEMIAUTO.yaml | GARDER(DOC/WFLOW/TASKS/T226_REFONTE_HOMING_SEMIAUTO/) | T226 ouverte ⬜ | statut tâches: T226=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T228_CONTRAT_ARMINGPERMIT_TEMPOS_INTERLOCK.yaml | GARDER(DOC/WFLOW/TASKS/T228_ARMINGPERMIT_TEMPOS_INTERLOCK/) | T228 ouverte ⬜ | statut tâches: T228=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T229_CONTRAT_FB_CYCLE_STEP_CONFIG_TREUIL_UNIQUE.yaml | GARDER(DOC/WFLOW/TASKS/T229_FB_CYCLE_STEP_CONFIG/) | T229 ouverte ⬜ | statut tâches: T229=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T230_CONTRAT_KOBOLD_PROTECTION_THERMIQUE.yaml | GARDER(DOC/WFLOW/TASKS/T230_KOBOLD_PROTECTION_THERMIQUE/) | T230 ouverte ⬜ | statut tâches: T230=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T235_CONTRAT_REFONTE_TRANSACTION_PRESET.yaml | GARDER(DOC/WFLOW/TASKS/T235_REFONTE_TRANSACTION_PRESET/) | T235 ouverte ⬜ | statut tâches: T235=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T253_CONTRAT_CALIB_BENNE_PERSISTANTE.yaml | GARDER(DOC/WFLOW/TASKS/T253_CALIB_BENNE_PERSISTANTE/) | T253 ouverte ⬜ | statut tâches: T253=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T255_CONTRAT_DYN_USER_MESSAGES_IHM.yaml | GARDER(DOC/WFLOW/TASKS/T255_DYN_USER_MESSAGES_IHM/) | T255 ouverte ⬜ | statut tâches: T255=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T258-A_CONTRAT_PREUVE_CYCLE_FRONTIERES_PRG03_PRG04.yaml | GARDER(DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/) | T258-A ouverte ⬜ | statut tâches: T258-A=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T258-B_CONTRAT_PLONGEE_KOBOLD_AX4_AX8.yaml | GARDER(DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/) | T258-B ouverte ⬜ | statut tâches: T258-B=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T258-C_CONTRAT_PRETENSION_FERMETURE_REMONTEE_AX9_AX12.yaml | GARDER(DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/) | T258-C ouverte ⬜ | statut tâches: T258-C=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T258-D_CONTRAT_MODE_ESSAI_FORCAGE_ETAPE.yaml | GARDER(DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/) | T258-D ouverte ⬜ | statut tâches: T258-D=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T258-E_CONTRAT_QUALIFICATION_AF_BUNDLE_SAT.yaml | GARDER(DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/) | T258-E ouverte ⬜ | statut tâches: T258-E=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T258_CONTRAT_CYCLE_SEMIAUTO_SAT_J2.yaml | GARDER(DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/) | T258 ouverte ⬜ | statut tâches: T258=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T261_CONTRAT_BYPASS_AUTOTEST_CANAL_POWER_KEEP_ALIVE.yaml | GARDER(DOC/WFLOW/TASKS/T261_BYPASS_AUTOTEST_POWER_KEEP_ALIVE/) | T261 ouverte ⬜ | statut tâches: T261=⬜
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/T262_BRIEF_SEUIL_FERMETURE_BENNE.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T262_CONTEXTE_AX10_STEP_CEILING.yaml | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T262_CONTRAT_AX10_CLOSE_BUCKET_THRESHOLD.yaml | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T262_CONTRAT_LOCAL_IHM_BLOCKS.yaml | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T262_CONTRAT_PHASE_B_BUCKET_OPENING_THRESHOLD.yaml | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/T262_IHM_FREEZE_EXTRACTION_START_OPENING_20260915.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/T262_PLAN_TRANSFERT_AX10_AX11_20260915.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/T262_REGISTRE_ACTIONS_AX10_STEP_CEILING_20260919.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/T262_VALIDATION_CODESYS_20260919.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T263_CONTRAT_BUCKET_SYNC_HOLD_4S.yaml | GARDER(DOC/WFLOW/TASKS/T263_BUCKET_SYNC_HOLD_4S/) | T263 ouverte ⬜ | statut tâches: T263=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T263_CONTRAT_IHM_IOHW_READONLY.yaml | GARDER(DOC/WFLOW/TASKS/T263_BUCKET_SYNC_HOLD_4S/) | T263 ouverte ⬜ | statut tâches: T263=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T264_CONTRAT_HOMING_BOOT_GUARD.yaml | GARDER(DOC/WFLOW/TASKS/T264_HOMING_BOOT_GUARD/) | T264 ouverte ⬜ | statut tâches: T264=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T264_CONTRAT_RETRAIT_BYPASS_POWER_CUTOFF_LIVRAISON.yaml | GARDER(DOC/WFLOW/TASKS/T264_HOMING_BOOT_GUARD/) | T264 ouverte ⬜ | statut tâches: T264=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T269_CONTRAT_MECAD_BUCKET_TOP.yaml | GARDER(DOC/WFLOW/TASKS/T269_MECAD_BUCKET_TOP/) | T269 ouverte ⬜ | statut tâches: T269=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T270_CONTRAT_AX12_LOADED_ASCENT_P5.yaml | GARDER(DOC/WFLOW/TASKS/T270_AX12_LOADED_ASCENT_P5/) | T270 ouverte ⬜ | statut tâches: T270=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T272_CONTRAT_M3_DESCENT_STATE_GATE.yaml | GARDER(DOC/WFLOW/TASKS/T272_M3_DESCENT_STATE_GATE/) | T272 ouverte ⬜ | statut tâches: T272=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T273_CONTRAT_WINCH_MAINTENANCE_DESCENTE_FREIN_REMONTEE_P1.yaml | GARDER(DOC/WFLOW/TASKS/T273_WINCH_MAINTENANCE_DESCENTE/) | T273 ouverte ⬜ | statut tâches: T273=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T278_CONTRAT_AU_ALARMS_FILTERING_AND_AUTO_RESET.yaml | GARDER(DOC/WFLOW/TASKS/T278_AU_ALARMS_FILTERING_AUTO_RESET/) | T278 ouverte ⬜ | statut tâches: T278=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T280_CONTRAT_TROUBLESHOOTING_WORKSPACE.yaml | GARDER(DOC/WFLOW/TASKS/T280_TROUBLESHOOTING_WORKSPACE/) | T280 ouverte ⬜ | statut tâches: T280=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T286_CONTRAT_REFACTOR_CI_NON_REGRESSION_A_G.yaml | GARDER(DOC/WFLOW/TASKS/T286_REFACTOR_CI_NON_REGRESSION/) | T286 ouverte ⬜ | statut tâches: T286=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T287_CONTRAT_M3_BUTEES_ESCALADE_GRADUEE.yaml | GARDER(DOC/WFLOW/TASKS/T287_BUTEES_ESCALADE_GRADUEE/) | T287 ouverte ⬜ | statut tâches: T287=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T288_CONTRAT_DISCORDANCE_CONTACTEURS_ABSENCE_MOUVEMENT.yaml | GARDER(DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/) | T288 ouverte ⬜ | statut tâches: T288=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T288_CONTRAT_PHASE2_REGISTRE_ERREURS.yaml | GARDER(DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/) | T288 ouverte ⬜ | statut tâches: T288=⬜
DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/T288_REGISTRE_ACTIONS_PHASE2_REGISTRE_ERREURS_20260915.md | GARDER(DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/) | T288 ouverte ⬜ | statut tâches: T288=⬜
DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/T288_TEST_DESIGN_PHASE2_REGISTRE_ERREURS_20260915.md | GARDER(DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/) | T288 ouverte ⬜ | statut tâches: T288=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T289_CONTRAT_EGOUTTAGE_IHM_SECONDES.yaml | GARDER(DOC/WFLOW/TASKS/T289_EGOUTTAGE_IHM_SECONDES/) | T289 ouverte ⬜ | statut tâches: T289=⬜
DOC/WFLOW/TASKS/T289_EGOUTTAGE_IHM_SECONDES/T289_PLAN_DECOMPTE_RESTANT_20260915.md | GARDER(DOC/WFLOW/TASKS/T289_EGOUTTAGE_IHM_SECONDES/) | T289 ouverte ⬜ | statut tâches: T289=⬜
DOC/WFLOW/TASKS/T289_EGOUTTAGE_IHM_SECONDES/T289_PLAN_EGOUTTAGE_IHM_SECONDES_20260915.md | GARDER(DOC/WFLOW/TASKS/T289_EGOUTTAGE_IHM_SECONDES/) | T289 ouverte ⬜ | statut tâches: T289=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T290_CONTRAT_EXTRACTION_PALIER2_TEMPORISE.yaml | GARDER(DOC/WFLOW/TASKS/T290_EXTRACTION_PALIER2_TEMPORISE/) | T290 ouverte ⬜ | statut tâches: T290=⬜
DOC/WFLOW/TASKS/T290_EXTRACTION_PALIER2_TEMPORISE/T290_PLAN_T291_LIMITES_TREUILS_20260915.md | GARDER(DOC/WFLOW/TASKS/T290_EXTRACTION_PALIER2_TEMPORISE/) | T290 ouverte ⬜, T291 ✅ | statut tâches: T290=⬜,T291=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T294_CONTRAT_TASK_MANAGER_PERFORMANCE.yaml | GARDER(DOC/WFLOW/TASKS/T294_TASK_MANAGER_PERFORMANCE/) | T294 ouverte ⬜ | statut tâches: T294=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T295_CONTRAT_AX15B_BUCKET_OPEN_TIMEOUT.yaml | GARDER(DOC/WFLOW/TASKS/T295_AX15B_BUCKET_OPEN_TIMEOUT/) | T295 ouverte ⬜ | statut tâches: T295=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T296_CONTRAT_M3_FREQUENCES_PERSISTANTES.yaml | GARDER(DOC/WFLOW/TASKS/T296_M3_FREQUENCES_PERSISTANTES/) | T296 ouverte ⬜ | statut tâches: T296=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T297_CONTRAT_CYCLE_IHM_FORCE_AX7.yaml | GARDER(DOC/WFLOW/TASKS/T297_CYCLE_IHM_FORCE_AX7/) | T297 ouverte ⬜ | statut tâches: T297=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T301_CONTRAT_CALIBRATION_ODOMETRIE_M3.yaml | GARDER(DOC/WFLOW/TASKS/T301_CALIBRATION_ODOMETRIE_M3/) | T301 ouverte ⬜ | statut tâches: T301=⬜
DOC/WFLOW/TASKS/T301_CALIBRATION_ODOMETRIE_M3/T301_PROCEDURE_CALIBRATION_ODOMETRIE_M3.md | GARDER(DOC/WFLOW/TASKS/T301_CALIBRATION_ODOMETRIE_M3/) | T301 ouverte ⬜ | statut tâches: T301=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T305_CONTRAT_TREUILS_CONTRAINTES_ELECTROTHERMIQUES.yaml | GARDER(DOC/WFLOW/TASKS/T305_TREUILS_CONTRAINTES_ELECTROTHERMIQUES/) | T305 ouverte ⬜ | statut tâches: T305=⬜
DOC/WFLOW/TASKS/T306_ROTATION_PHASE/T306_BRIEF_ROTATION_PHASE_V1_TRANSMISSION.md | GARDER(DOC/WFLOW/TASKS/T306_ROTATION_PHASE/) | T306 ouverte ⬜ | statut tâches: T306=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T306_CONTRAT_PHASE1_INJECTION_SIM.yaml | GARDER(DOC/WFLOW/TASKS/T306_ROTATION_PHASE/) | T306 ouverte ⬜ | statut tâches: T306=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T306_CONTRAT_VERIFICATION_DEFAUT_ROTATION_PHASE.yaml | GARDER(DOC/WFLOW/TASKS/T306_ROTATION_PHASE/) | T306 ouverte ⬜ | statut tâches: T306=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T308_CONTRAT_PCT_FERMETURE_BENNE_REMONTEE.yaml | GARDER(DOC/WFLOW/TASKS/T308_PCT_FERMETURE_BENNE_REMONTEE/) | T308 ouverte ⬜ | statut tâches: T308=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T310_CONTRAT_TREUILS_VITESSE_CABLE_PALIER.yaml | GARDER(DOC/WFLOW/TASKS/T310_TREUILS_VITESSE_CABLE_PALIER/) | T310 ouverte ⬜ | statut tâches: T310=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T311_CONTRAT_CYCLE_HOMING_BUG.yaml | GARDER(DOC/WFLOW/TASKS/T311_CYCLE_HOMING_BUG/) | T311 ouverte ⬜ | statut tâches: T311=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T312_CONTRAT_EXPORT_MESSAGES_OPERATEUR.yaml | GARDER(DOC/WFLOW/TASKS/T312_EXPORT_MESSAGES_OPERATEUR/) | T312 ouverte ⬜ | statut tâches: T312=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T313_CONTRAT_GVL_TROUBLESHOOTING_CHRONOLOGIQUE.yaml | GARDER(DOC/WFLOW/TASKS/T313_GVL_TROUBLESHOOTING_CHRONOLOGIQUE/) | T313 ouverte ⬜ | statut tâches: T313=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T316_CONTRAT_SIMBENCH_FIDELITE_TREUILS.yaml | GARDER(DOC/WFLOW/TASKS/T316_SIMBENCH_FIDELITE_TREUILS/) | T316 ouverte ⬜ | statut tâches: T316=⬜
DOC/WFLOW/TASKS/T317_SIMBENCH_TREUIL_ELECTRIQUE/T317_BROUILLON_ARCHITECTURE_BLOCS_ST.md | GARDER(DOC/WFLOW/TASKS/T317_SIMBENCH_TREUIL_ELECTRIQUE/) | T317 ouverte ⬜ | statut tâches: T317=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T317_CONTRAT_SIMBENCH_TREUIL_ELECTRIQUE.yaml | GARDER(DOC/WFLOW/TASKS/T317_SIMBENCH_TREUIL_ELECTRIQUE/) | T317 ouverte ⬜ | statut tâches: T317=⬜
DOC/WFLOW/TASKS/T317_SIMBENCH_TREUIL_ELECTRIQUE/T317_PLAN_SIMBENCH_TREUIL_ELECTRIQUE.md | GARDER(DOC/WFLOW/TASKS/T317_SIMBENCH_TREUIL_ELECTRIQUE/) | T317 ouverte ⬜ | statut tâches: T317=⬜
DOC/WFLOW/TASKS/T317_SIMBENCH_TREUIL_ELECTRIQUE/T317_REFERENCE_PROTOTYPE_PYTHON_FONCTIONS.md | GARDER(DOC/WFLOW/TASKS/T317_SIMBENCH_TREUIL_ELECTRIQUE/) | T317 ouverte ⬜ | statut tâches: T317=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T318_CONTRAT_SIMBENCH_PROFIL_SIMPLE.yaml | GARDER(DOC/WFLOW/TASKS/T318_SIMBENCH_PROFIL_SIMPLE/) | T318 ouverte ⬜ | statut tâches: T318=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T322_CONTRAT_MISE_EN_SERVICE_RECALAGE.yaml | GARDER(DOC/WFLOW/TASKS/T322_MISE_EN_SERVICE_RECALAGE/) | T322 ouverte ⬜ | statut tâches: T322=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T323_CONTRAT_BENNE_NON_REFERENCEE_DIAGNOSTIC.yaml | GARDER(DOC/WFLOW/TASKS/T323_BENNE_NON_REFERENCEE_DIAGNOSTIC/) | T323 ouverte ⬜ | statut tâches: T323=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T325_CONTRAT_D18_NEUTRE_ANALYSE_RISQUE.yaml | GARDER(DOC/WFLOW/TASKS/T325_D18_INTERLOCK_DIRECTION/) | T325 ouverte ⬜ | statut tâches: T325=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T327_CONTRAT_MANUAL_BUCKET_LIMITS_PHASE_JOG.yaml | GARDER(DOC/WFLOW/TASKS/T327_MANUAL_BUCKET_LIMITS_PHASE_JOG/) | T327 ouverte ⬜ | statut tâches: T327=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T331_CONTRAT_AX15B_REPLI_TREUILS.yaml | GARDER(DOC/WFLOW/TASKS/T331_AX15B_REPLI_TREUILS/) | T331 ouverte ⬜ | statut tâches: T331=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T331_CONTRAT_AX1_POSTURE_DIAGNOSTIC_REMISE.yaml | GARDER(DOC/WFLOW/TASKS/T331_AX15B_REPLI_TREUILS/) | T331 ouverte ⬜ | statut tâches: T331=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T334_CONTRAT_AUTO_CYCLE_M3_OVERSHOOT.yaml | GARDER(DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/) | T334 ouverte ⬜ | statut tâches: T334=⬜
DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/T334_PLAN_PHASE3_AUTORITE_ARRET_AXE.md | GARDER(DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/) | T334 ouverte ⬜ | statut tâches: T334=⬜
DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/T334_PROCEDURE_TRACE_M3_DEUX_CHEMINS.md | GARDER(DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/) | T334 ouverte ⬜ | statut tâches: T334=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T338_CONTRAT_SIM_ENCODER_FLOOR.yaml | GARDER(DOC/WFLOW/TASKS/T338_SIM_ENCODER_FLOOR/) | T338 ouverte ⬜ | statut tâches: T338=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T339_CONTRAT_BENNE_TESTS_DOC_REALIGN.yaml | GARDER(DOC/WFLOW/TASKS/T339_BENNE_TESTS_DOC_REALIGN/) | T339 ouverte ⬜ | statut tâches: T339=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T340_CONTRAT_HOMING_LOCKED_ASCENT.yaml | SUPPRIMER | T340 abandonnée ❌ | statut tâches: T340=❌
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T341_CONTRAT_CFGT330_NORMALIZER_FB.yaml | GARDER(DOC/WFLOW/TASKS/T341_CFGT330_NORMALIZER_FB/) | T341 ouverte ⬜ | statut tâches: T341=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T342_CONTRAT_SIM_REINJECTION_SILENCIEUSE.yaml | GARDER(DOC/WFLOW/TASKS/T342_SIM_REINJECTION_SILENCIEUSE/) | T342 ouverte ⬜ | statut tâches: T342=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T346_CONTRAT_BORNE_RECUL.yaml | GARDER(DOC/WFLOW/TASKS/T346_BORNE_RECUL/) | T346 ouverte ⬜ | statut tâches: T346=⬜
DOC/WFLOW/TASKS/T346_BORNE_RECUL/T346_PLAN_BORNE_RECUL.md | GARDER(DOC/WFLOW/TASKS/T346_BORNE_RECUL/) | T346 ouverte ⬜ | statut tâches: T346=⬜
DOC/WFLOW/TASKS/T346_BORNE_RECUL/T346_PLAN_TEST_BORNE_RECUL.md | GARDER(DOC/WFLOW/TASKS/T346_BORNE_RECUL/) | T346 ouverte ⬜ | statut tâches: T346=⬜
DOC/WFLOW/TASKS/T347_DUREE_CYCLE_MIN_SEC/T347_BRIEF_DUREE_CYCLE_MIN_SEC.md | GARDER(DOC/WFLOW/TASKS/T347_DUREE_CYCLE_MIN_SEC/) | T347 ouverte ⬜ | statut tâches: T347=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T347_CONTRAT_DUREE_CYCLE_MIN_SEC.yaml | GARDER(DOC/WFLOW/TASKS/T347_DUREE_CYCLE_MIN_SEC/) | T347 ouverte ⬜ | statut tâches: T347=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T349_CONTRAT_AX15A_AFFICHAGE_GESTE.yaml | GARDER(DOC/WFLOW/TASKS/T349_AX15A_AFFICHAGE_GESTE/) | T349 ouverte ⬜ | statut tâches: T349=⬜
DOC/WFLOW/TASKS/T351_CARTOGRAPHIE_TREUILS/T351_BRIEF_CARTOGRAPHIE_JOYSTICK_TREUILS.md | GARDER(DOC/WFLOW/TASKS/T351_CARTOGRAPHIE_TREUILS/) | T351 ouverte ⬜ | statut tâches: T351=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T351_CONTRAT_CARTOGRAPHIE_TREUILS.yaml | GARDER(DOC/WFLOW/TASKS/T351_CARTOGRAPHIE_TREUILS/) | T351 ouverte ⬜ | statut tâches: T351=⬜
DOC/WFLOW/TASKS/T351_CARTOGRAPHIE_TREUILS/T351_REPONSE_Q1_Q17.md | GARDER(DOC/WFLOW/TASKS/T351_CARTOGRAPHIE_TREUILS/) | T351 ouverte ⬜ | statut tâches: T351=⬜
DOC/WFLOW/TASKS/T353_OUTIL_WEB_CARTOGRAPHIE/T353_BRIEF_OUTIL_WEB_CARTOGRAPHIE_INTERACTIVE.md | GARDER(DOC/WFLOW/TASKS/T353_OUTIL_WEB_CARTOGRAPHIE/) | T353 ouverte ⬜ | statut tâches: T353=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T353_CONTRAT_OUTIL_WEB_CARTOGRAPHIE.yaml | GARDER(DOC/WFLOW/TASKS/T353_OUTIL_WEB_CARTOGRAPHIE/) | T353 ouverte ⬜ | statut tâches: T353=⬜
DOC/WFLOW/TASKS/T354_ASYMETRIE_GARDE_M1_M2/T354_BRIEF_ASYMETRIE_GARDE_M1_M2.md | GARDER(DOC/WFLOW/TASKS/T354_ASYMETRIE_GARDE_M1_M2/) | T354 ouverte ⬜ | statut tâches: T354=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T354_CONTRAT_ASYMETRIE_GARDE_M1_M2.yaml | GARDER(DOC/WFLOW/TASKS/T354_ASYMETRIE_GARDE_M1_M2/) | T354 ouverte ⬜ | statut tâches: T354=⬜
DOC/WFLOW/TASKS/T358_FORCESTEP/T358_BRIEF_FORCESTEP_SIMPLIFICATION_SANS_GARDE.md | GARDER(DOC/WFLOW/TASKS/T358_FORCESTEP/) | T358 ouverte ⬜ | statut tâches: T358=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T358_CONTRAT_FORCESTEP_SANS_GARDE.yaml | GARDER(DOC/WFLOW/TASKS/T358_FORCESTEP/) | T358 ouverte ⬜ | statut tâches: T358=⬜
DOC/WFLOW/TASKS/T358_FORCESTEP/T358_NOTE_APPLICATION_FORCESTEP_SANS_GARDE.md | GARDER(DOC/WFLOW/TASKS/T358_FORCESTEP/) | T358 ouverte ⬜ | statut tâches: T358=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T359_CONTRAT_AUTORESET_NOOP.yaml | GARDER(DOC/WFLOW/TASKS/T359_AUTORESET_NOOP/) | T359 ouverte ⬜ | statut tâches: T359=⬜
DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/T367_BRIEF_DIAGNOSTIC_DEFAUTS_BOOT.md | GARDER(DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/) | T367 ouverte ⬜ | statut tâches: T367=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T367_CONTRAT_ACQ_AUTO_BOOT_ET_REARM.yaml | GARDER(DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/) | T367 ouverte ⬜ | statut tâches: T367=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T367_CONTRAT_REARMEMENT_ACQUITTEMENT.yaml | GARDER(DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/) | T367 ouverte ⬜ | statut tâches: T367=⬜
DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/T367_NOTE_APPLICATION_ACQ_AUTO_BOOT_ET_REARM.md | GARDER(DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/) | T367 ouverte ⬜ | statut tâches: T367=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T368_CONTRAT_TEMPS_ECOULE_BANDEAU_AX13.yaml | GARDER(DOC/WFLOW/TASKS/T368_TEMPS_ECOULE_BANDEAU_AX13/) | T368 ouverte ⬜ | statut tâches: T368=⬜
DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/T370_BRIEF_C4_ACTIVATION_STUCKOPEN.md | GARDER(DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/) | T370 ouverte ⬜ | statut tâches: T370=⬜
DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/T370_BRIEF_DISCORDANCE_CONTACTEURS.md | GARDER(DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/) | T370 ouverte ⬜ | statut tâches: T370=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T370_CONTRAT_CARTOGRAPHIE_DISCORDANCES.yaml | GARDER(DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/) | T370 ouverte ⬜ | statut tâches: T370=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T370_CONTRAT_STUCKOPEN.yaml | GARDER(DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/) | T370 ouverte ⬜ | statut tâches: T370=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T371_BRIEF_FAUX_VERT_MOTIONCHECKLIST_V2_TRANSMISSION.md | SUPPRIMER | T371 terminée ✅ | statut tâches: T371=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T371_CONTRAT_FAUX_VERT_MOTIONCHECKLIST.yaml | SUPPRIMER | T371 terminée ✅ | statut tâches: T371=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T371_NOTE_APPLICATION_FAUX_VERT_MOTIONCHECKLIST.md | A_VERIFIER | Note application transverse possible, T371 ✅ | statut tâches: T371=✅
DOC/WFLOW/TASKS/T372_REGISTRE_CI_AUTO_COHERENT/T372_BRIEF_GENERATEUR_TEMPLATE_TRACE.md | GARDER(DOC/WFLOW/TASKS/T372_REGISTRE_CI_AUTO_COHERENT/) | T372 ouverte ⬜ | statut tâches: T372=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T372_CONTRAT_REGISTRE_CI_AUTO_COHERENT.yaml | GARDER(DOC/WFLOW/TASKS/T372_REGISTRE_CI_AUTO_COHERENT/) | T372 ouverte ⬜ | statut tâches: T372=⬜
DOC/WFLOW/TASKS/T373_INREFERENCINGMODE_FENETRE_ETROITE/T373_BRIEF_INREFERENCINGMODE_FENETRE_ETROITE.md | GARDER(DOC/WFLOW/TASKS/T373_INREFERENCINGMODE_FENETRE_ETROITE/) | T373 ouverte ⬜ | statut tâches: T373=⬜
DOC/WFLOW/TASKS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS/T374_BRIEF_DSH_CONDITIONS_EXISTANTES.md | GARDER(DOC/WFLOW/TASKS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS/) | T374 ouverte ⬜ | statut tâches: T374=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T374_CONTRAT_DSH_CONDITIONS_EXISTANTES.yaml | GARDER(DOC/WFLOW/TASKS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS/) | T374 ouverte ⬜ | statut tâches: T374=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T374_CONTRAT_MAINT_N2_AUDIT.yaml | GARDER(DOC/WFLOW/TASKS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS/) | T374 ouverte ⬜ | statut tâches: T374=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T374_CONTRAT_MAINT_N2_BOUTONS_CODE.yaml | GARDER(DOC/WFLOW/TASKS/T374_AUDIT_MAINT_N2_BOUTONS_MOTEURS/) | T374 ouvert ⬜ | statut tâches: T374=⬜
DOC/WFLOW/TASKS/T375_MESSAGES_BLOCAGES_SILENCIEUX/T375_BRIEF_T365_MESSAGES_SILENCIEUX_V1.md | GARDER(DOC/WFLOW/TASKS/T375_MESSAGES_BLOCAGES_SILENCIEUX/) | T375 et T365 ouverts ⬜ | statut tâches: T375=⬜,T365=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T375_CONTRAT_MESSAGES_BLOCAGES_SILENCIEUX.yaml | GARDER(DOC/WFLOW/TASKS/T375_MESSAGES_BLOCAGES_SILENCIEUX/) | T375 ouvert ⬜ | statut tâches: T375=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T375_CONTRAT_MOT7_RESET_AC600.yaml | GARDER(DOC/WFLOW/TASKS/T375_MESSAGES_BLOCAGES_SILENCIEUX/) | T375 ouvert ⬜ | statut tâches: T375=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T377_CONTRAT_HOMING_MANUEL_SANS_CONTACT_TOP.yaml | GARDER(DOC/WFLOW/TASKS/T377_HOMING_MANUEL_SANS_CONTACT_TOP/) | T377 en cours ⏳ | statut tâches: T377=⏳
DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/T383_BRIEF_MICROSTEP_DECHARGE_V1.md | GARDER(DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/) | T383 ouvert ⬜ | statut tâches: T383=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T386_CONTRAT_ROTATION_PHASE_POWERCUTOFF.yaml | GARDER(DOC/WFLOW/TASKS/T386_ROTATION_PHASE_POWERCUTOFF/) | T386 ouvert ⬜ | statut tâches: T386=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T387_CONTRAT_FENETRE_BENNE.yaml | GARDER(DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/) | T387 ouvert ⬜ | statut tâches: T387=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T387_CONTRAT_MECAB_SOURCE_COMMANDE.yaml | GARDER(DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/) | T387 ouvert ⬜ | statut tâches: T387=⬜
DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/T387_CORRECTION_CONSIGNE_SECURITE_V1.md | GARDER(DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/) | T387 ouvert ⬜ | statut tâches: T387=⬜
DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/T387_MESSAGE_AGENT_BENNE_V1.md | GARDER(DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/) | T387 ouvert ⬜ | statut tâches: T387=⬜
DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/T387_NOTE_APPLICATION_FENETRE_BENNE.md | GARDER(DOC/WFLOW/TASKS/T387_FENETRE_BENNE_SECURITE/) | T387 ouvert ⬜ | statut tâches: T387=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T391_CONTRAT_M3_ANYFAULT.yaml | GARDER(DOC/WFLOW/TASKS/T391_M3_ANYFAULT/) | T391 ouvert ⬜ | statut tâches: T391=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T397_CONTRAT_CALIBRATION_RESET_PULSE_DIAG.yaml | GARDER(DOC/WFLOW/TASKS/T397_CALIBRATION_RESET_PULSE_DIAG/) | T397 ouvert ⬜ | statut tâches: T397=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T399_CONTRAT_TWINBENCH_HYBRID_ROADMAP.yaml | A_VERIFIER | TwinBench gelé, décision archive à confirmer | statut tâches: T399=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T399_PLAN_TWINBENCH_HYBRID_PLC_OPENMODELICA.md | A_VERIFIER | TwinBench gelé, décision archive à confirmer | statut tâches: T399=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T400_CONTRAT_FICHE_MODELISATION_M3.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T400=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T400_FICHE_MODELISATION_TRANSLATION_M3.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T400=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T401_CATALOGUE_SIGNAUX_M3_POC.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T401=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T401_CONTRAT_POC_OPENMODELICA_M3_MINIMAL.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T401=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T402_CONTRAT_POC_COMMUNICATION_CODESYS_SIM_M3.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T402=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T403_CONTRAT_AIGUILLAGE_M3_OPENMODELICA.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T403=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T405_CONTRAT_POC_M3_LIVE_FMU_QML.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T405=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T406_CONTRAT_TWINBENCH_CONTRAT_LIAISON.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T406=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T406_PLAN_TWINBENCH_CONTRAT_LIAISON.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T406=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T408_CONTRAT_POC_UDP_NATIF_CONTROL_WIN.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T408=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T408_NOTE_APPLICATION_POC_UDP_NATIF_CONTROL_WIN.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T408=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T408_PLAN_POC_UDP_NATIF_CONTROL_WIN.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T408=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T409_AUDIT_FINAL.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T409=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T409_CONTRAT_ANIMATION_REVIEW.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T409=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T409_CONTRAT_FMU_CONTROL_WIN_INJECTION.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T409=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T409_CONTRAT_T413_VISUALISATION_M3.yaml | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T409=⬜,T413=?
DOC/WFLOW/TASKS/T399_TWINBENCH/T409_NOTE_APPLICATION_FMU_CONTROL_WIN.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T409=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T409_PLAN_FMU_CONTROL_WIN_INJECTION.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T409=⬜
DOC/WFLOW/TASKS/T399_TWINBENCH/T409_PROCEDURE_TEST_CONTROL_WIN.md | A_VERIFIER | T40x TwinBench gelé, décision à confirmer | statut tâches: T409=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T415-B_CONTRAT_M3_LIEN_EXTERNE_SIMBENCH.yaml | A_VERIFIER | T415 TwinBench gelé, décision à confirmer | statut tâches: T415-B=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T415-G_CONTRAT_TWINBENCH_V2.yaml | A_VERIFIER | T415 TwinBench gelé, décision à confirmer | statut tâches: T415-G=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T415_CONTRAT_RELANCE_LANCEUR_M3.yaml | A_VERIFIER | T415 TwinBench gelé, décision à confirmer | statut tâches: T415=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T415_CONTRAT_TWINBENCH_PLATFORM_SIMULATOR.yaml | A_VERIFIER | T415 TwinBench gelé, décision à confirmer | statut tâches: T415=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T417_CONTRAT_SIMBENCH_M3_FIDELITE_ROUE_LIBRE.yaml | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause ⏸️ | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T417_CONTRAT_SIMULATION_M3_REALISTE.yaml | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_PLAN_SIMBENCH_M3_ROUE_LIBRE.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T418_PREUVE_BUNDLE_GENERATION.txt | SUPPRIMER | preuve T418 terminée | statut tâches: T418=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T418_PREUVE_CI_BASELINE_METIER.txt | SUPPRIMER | preuve T418 terminée | statut tâches: T418=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T418_PREUVE_CI_SIMULATION.txt | SUPPRIMER | preuve T418 terminée | statut tâches: T418=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T418_PREUVE_G200_LIAISON.txt | SUPPRIMER | preuve T418 terminée | statut tâches: T418=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T418_PREUVE_GATES_COMPLETS.txt | SUPPRIMER | preuve T418 terminée | statut tâches: T418=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T421_CONTRAT_FIDELITE_DYNAMIQUE_TREUILS.yaml | SUPPRIMER | contrat T421 terminé | statut tâches: T421=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T423_CONTRAT_IHM_PACK1_CORRECTIFS.yaml | SUPPRIMER | contrat T423 terminé | statut tâches: T423=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T424_CONTRAT_BANC_AFFICHAGE_VOLET1.yaml | SUPPRIMER | contrat T424 terminé | statut tâches: T424=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T425_CONTRAT_CI_SOURCE_DEFAUTS.yaml | GARDER(DOC/WFLOW/TASKS/T425_CI_SOURCE_DEFAUTS/) | T425 à faire | statut tâches: T425=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T426_CONTRAT_PILOTAGE_TACHES_INVESTIGATIONS.yaml | A_VERIFIER | R7 T426 encore ouvert dans TASKS.yaml mais abandon validé (plan T427 v2.0 §4 L1) -> confirmer SUPPRIMER | statut tâches: T426=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T427_CONTRAT_WORKFLOW_SKILL_ET_CONTRAT_ETENDU.yaml | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427_NOTE_WORKFLOW_SKILL_ET_CONTRAT_ETENDU.md | GARDER(DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/) | T427 en pause | statut tâches: T427=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/T428_CONTRAT_LOT1_VALEURS_TROMPEUSES.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T428_CONTRAT_LOT1_VALEURS_TROMPEUSES.yaml | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/T428_CONTRAT_LOT5_GUIDE_DEPANNAGE.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T428_CONTRAT_LOT5_GUIDE_DEPANNAGE.yaml | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/T428_CONTRAT_REFACTOR_TROUBLESHOOTING.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/T428_CONTRAT_REFACTOR_TROUBLESHOOTING.yaml | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/TXXX_CONTROLE_STRUCTURE_CONTRACTS_20261110.json | A_VERIFIER | audit transverse sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/TXXX_REVUE_CONTRACTS_DEEPSEEK_V4_1_CHALLENGE_20261110.md | A_VERIFIER | revue transverse sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/TXXX_REVUE_CONTRACTS_DEEPSEEK_V4_1_LOT1_20261110.md | A_VERIFIER | revue transverse sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/TXXX_REVUE_CONTRACTS_DEEPSEEK_V4_1_LOT2_20261110.md | A_VERIFIER | revue transverse sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/TXXX_REVUE_CONTRACTS_DEEPSEEK_V4_1_LOT3_20261110.md | A_VERIFIER | revue transverse sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/CONTRACTS/TXXX_TRIAGE_CONTRACTS_VS_TASKS_20261110.md | A_VERIFIER | tri transverse sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/T288_REVUE_PHASE2_REGISTRE_ERREURS_20260915.md | GARDER(DOC/WFLOW/TASKS/T288_DISCORDANCE_CONTACTEURS/) | T288 à faire | statut tâches: T288=⬜
DOC/WFLOW/TASKS/T291-B_POSITION_M2_AX12/T291-B_REVUE_HISTORIQUE_GIT_AX12_20260915.md | GARDER(DOC/WFLOW/TASKS/T291-B_POSITION_M2_AX12/) | T291-B à faire | statut tâches: T291-B=⬜
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_REVUE_AGENT_SESSION_SUPERVISION_20261102.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/T429_PROMPT_AUDIT_REVIEW_SESSION.md | A_VERIFIER | R4/R7 prompt ponctuel sur T429 (statut TASKS.yaml=⏳, gelée en plan T427 v2.0) -> confirmer SUPPRIMER ou garder | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/T429_PROMPT_CHALLENGE_MEMOIRE_LONG_TERME_DRIFT.md | A_VERIFIER | R4/R7 prompt ponctuel sur T429 (statut TASKS.yaml=⏳, gelée en plan T427 v2.0) -> confirmer SUPPRIMER ou garder | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/T429_PROMPT_CHALLENGE_SUPERVISOR_PROMPTS_ET_DRIFT.md | A_VERIFIER | R4/R7 prompt ponctuel sur T429 (statut TASKS.yaml=⏳, gelée en plan T427 v2.0) -> confirmer SUPPRIMER ou garder | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/T429_PROMPT_REVIEW_B_AVEC_PREUVES.md | A_VERIFIER | R4/R7 prompt ponctuel sur T429 (statut TASKS.yaml=⏳, gelée en plan T427 v2.0) -> confirmer SUPPRIMER ou garder | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_REVUE_CHALLENGE_MEMOIRE_LONG_TERME_DRIFT.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | R2 revue liée à T429 (statut TASKS.yaml=⏳, gelée en plan T427 v2.0) | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/T429_REVUE_SUPERVISOR_PROMPTS_ET_DRIFT.md | A_VERIFIER | R4/R7 prompt ponctuel sur T429 (statut TASKS.yaml=⏳, gelée en plan T427 v2.0) -> confirmer SUPPRIMER ou garder | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_AGY_20261102.json | A_VERIFIER | preuve capture sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_CLAUDE_20261102.json | A_VERIFIER | preuve capture sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_CLAUDE_AUTH_20261102.json | A_VERIFIER | preuve capture sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_CODEX_20261102.json | A_VERIFIER | preuve capture sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_LIVE_AGY_20261102.json | A_VERIFIER | preuve capture sans tâche identifiée | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_LIVE_CLAUDE_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_LIVE_CODEX_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_SOURCE_ASSOCIATIONS_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_TUI_AGY_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_TUI_CLAUDE_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_TUI_CODEX_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_CAPTURE_VALIDATION_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_SUPERVISION_DEEPSEEK_V41_SMOKE_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_SUPERVISION_OLLAMA_SMOKE_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_SUPERVISION_OLLAMA_WARM_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_SUPERVISION_SERVICE_FINAL_SMOKE_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PREUVE_SUPERVISION_SERVICE_REAL_JUDGE_20261102.json | SUPPRIMER | Preuve de session, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PROMPT_CHALLENGE_AGENT_A_CONTRAT_C1.md | SUPPRIMER | Prompt ponctuel, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PROMPT_CHALLENGE_INTEGRATION_MEMOIRE_LOT_C1.md | SUPPRIMER | Prompt ponctuel, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PROMPT_CHALLENGE_ISOLATION_PERIMETRES_COLLABORATIFS.md | SUPPRIMER | Prompt ponctuel, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_PROMPT_REVIEW_AGENT_B_CONTRAT_C1.md | SUPPRIMER | Prompt ponctuel, tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_REVUE_ARBITRAGE_AGENT_B_CONTRAT_C1.md | SUPPRIMER | Revue liée à tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_REVUE_CHALLENGE_AGENT_A_CONTRAT_C1.md | SUPPRIMER | Revue liée à tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_REVUE_CHALLENGE_INTEGRATION_MEMOIRE_LOT_C1.md | SUPPRIMER | Revue liée à tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/REVIEWS/TXXX_REVUE_CHALLENGE_ISOLATION_PERIMETRES.md | SUPPRIMER | Revue liée à tâche TXXX absente du catalogue | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T183_RAPPORT_AUDIT_CONFORMITE_ENCODER_CENTRE_PLAGE_20260830_v1.0.md | A_VERIFIER | T183=? mais rapport d'audit machine potentiellement référence | statut tâches: T183=?
DOC/WFLOW/TASKS/T213_DIAGNOSTIC_HOMING_M2/T213_BRIEFING_DIAGNOSTIC_HOMING_M2_20261102_v1.0.md | GARDER(DOC/WFLOW/TASKS/T213_DIAGNOSTIC_HOMING_M2/) | Tâche T213 ouverte (⬜) | statut tâches: T213=⬜
DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/T258_PLAN_EXECUTION_CYCLE_SEMIAUTO_SAT_20260905_v1.0.md | GARDER(DOC/WFLOW/TASKS/T258_CYCLE_SEMIAUTO_SAT_J2/) | Tâche T258 ouverte (⬜) | statut tâches: T258=⬜
DOC/WFLOW/TASKS/T306_ROTATION_PHASE/T306_DSH_RUN_CHALLENGE_LOT_PHASE1_20260922_v1.0.md | GARDER(DOC/WFLOW/TASKS/T306_ROTATION_PHASE/) | Tâche T306 ouverte (⬜) | statut tâches: T306=⬜
DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/T383_DSH_RUN_AUDIT_DIFF_0358C631_20260922_v1.0.md | GARDER(DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/) | Tâche T383 ouverte (⬜) | statut tâches: T383=⬜
DOC/WFLOW/TASKS/T409_POC_M3_FMU_CONTROL_WIN/T409_RAPPORT_ETAT_POC_M3_FMU_CONTROL_WIN_20261008_v1.0.md | GARDER(DOC/WFLOW/TASKS/T409_POC_M3_FMU_CONTROL_WIN/) | Tâche T409 ouverte (⬜) | statut tâches: T409=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T415-A_INVENTAIRE_TWINBENCH_20261002_v1.0.md | SUPPRIMER | T415-A ✅ et TwinBench gelé | statut tâches: T415-A=✅
DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/T415-G_CHALLENGE_SIMULATEUR_M3_PLAN_20261004_v1.0.md | GARDER(DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/) | R2 tâche T415-G ouverte (⬜, TwinBench en pause et non abandonnée) | statut tâches: T415-G=⬜
DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/T415-G_CHALLENGE_TWINBENCH_V2_20261002_v1.0.md | GARDER(DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/) | R2 tâche T415-G ouverte (⬜, TwinBench en pause et non abandonnée) | statut tâches: T415-G=⬜
DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/T415-G_DOSSIER_SIMULATEUR_M3_ETAT_ET_PLAN_20261004_v1.0.md | GARDER(DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/) | R2 tâche T415-G ouverte (⬜, TwinBench en pause et non abandonnée) | statut tâches: T415-G=⬜
DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/T415-G_PROPOSITION_TWINBENCH_V2_20261002_v1.0.md | GARDER(DOC/WFLOW/TASKS/T415_TWINBENCH_PLATFORM_SIMULATOR/) | R2 tâche T415-G ouverte (⬜, TwinBench en pause et non abandonnée) | statut tâches: T415-G=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/APRES_DISSIPATION_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/APRES_G518_COUVERTURE_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/APRES_G518_COUVERTURE_R2_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/APRES_RETOUR_FREQUENCE_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/APRES_RETOUR_FREQUENCE_R2_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/AUDIT_HARNAIS_WORKFLOW_AB_20261031.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/AVIS_ADHERENCE_GLM_20261031.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/AVIS_ESSAIS_AX14_DEEPSEEK_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/AVIS_FROTTEMENT_DEEPSEEK_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | Tâche T417 en pause (⏸️) | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/AVIS_INTEGRATION_GLM_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, avis lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/AVIS_TEMPORISATION_20261031.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, avis lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/AVIS_VETO_AX15_GLM_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, avis lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/BASELINE_DYNAMIQUE_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/BASELINE_DYNAMIQUE_REPRODUCTIBLE_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CHRONOLOGIE_94_95_20261031.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CI_CYCLE_AX14_AX15_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CI_CYCLE_AX14_AX15_R2_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CI_CYCLE_AX14_AX15_R3_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CI_CYCLE_AX14_AX15_R4_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CI_CYCLE_AX14_AX18_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CI_SIMBENCH_M3_CHRONOLOGIE_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CI_SIMBENCH_M3_CHRONOLOGIE_R2_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_AUTO_R11_20261101/runtime.log | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, journal lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_AUTO_R11_20261101/runtime.py | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, script lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_AUTO_R11_20261101/samples.csv | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_R8_20261101/ANALYSE_ARRET.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_R8_20261101/RESULTAT.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_R8_20261101/runtime.log | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, journal lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_R8_20261101/runtime.py | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, script lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/CODESYS_R8_20261101/samples.csv | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/CONTRE_EXPERTISE_DEEPSEEK_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, avis lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/CONTRE_EXPERTISE_GLM_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, avis lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/DYNAMIQUE_D1_20261031.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/DYNAMIQUE_D1_REJEU_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/ESSAIS_PENTE_FREIN_20261030.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/FRONTIERE_ADHERENCE_20261031.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/FRONTIERE_ADHERENCE_CORRIGE_20261031.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/FRONTIERE_ADHERENCE_R2_20261031.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/FRONTIERE_ADHERENCE_R3_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/FRONTIERE_ADHERENCE_REJEU_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R10_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R11_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R12_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R13_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R14_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R15_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R16_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R17_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, donnée liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R18_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R19_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R20_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R21_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R4_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R5_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R6_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R7_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R8_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/INTEGRATION_M3_CYCLE_REJEU_R9_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PLAN_INVESTIGATION_20261031.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, plan actif | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PLAN_TEST_UTILISATEUR_T417_M3_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, plan de test | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PROMPT_AGENT_A_AUDIT_CODE.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, prompt lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PROMPT_AGENT_B_TRACE_REELLE.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, prompt lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PROMPT_AGENT_C_DEFAUTS_PHYSIQUES.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, prompt lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PROMPT_CONTRE_EXPERTISE_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, prompt lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PROPOSITION_PILOTAGE_ET_BANCS_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, proposition liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/RAPPORT_AGENT_A_AUDIT_CODE.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, rapport lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/RAPPORT_AGENT_B_TRACE_REELLE.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, rapport lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/RAPPORT_AGENT_C_DEFAUTS_PHYSIQUES.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, rapport lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REPRISE_PREUVES_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, registre de preuves | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_D1_DEEPSEEK_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_D1_GLM_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_D2_DEEPSEEK_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_D2_GLM_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_OVERRUN_R19_DEEPSEEK_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_OVERRUN_R19_GLM_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_STOP_P1_DEEPSEEK_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/REVIEW_STOP_P1_GLM_20261101.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, revue liée | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/SIMBENCH_D1_20261031.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T417_ANALYSES/SIMBENCH_M3_REJEU_20261101.json | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, artefact lié | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/T417_ETUDE_CONCEPTION_SIMULATION_TRANSLATION_M3_20261029_v1.0.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause, dossier de conception | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T421_HANDOVER_SESSION_20261029_v1.0.md | SUPPRIMER | T421 terminée, passation de session | statut tâches: T421=✅
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/CARTE_AU.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, carte de flux | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/CARTE_AU.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, carte de flux | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/CARTE_M1.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, carte de flux | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/CARTE_M1.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, carte de flux | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/CARTE_M2.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, carte de flux | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/CARTE_M2.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, carte de flux | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/CARTE_M3.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, carte de flux | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/CARTE_M3.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, document principal | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/README.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, index du dossier | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/RESULTATS_INVENTAIRE.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, résultats de travail | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/commandes_ihm.json | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/cone_AU.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/cone_M1.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/cone_M2.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/cone_M3.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/edges_AU.json | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/edges_M1.json | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/edges_M2.json | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/edges_M3.json | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/donnees/troubleshooting_inventory.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, donnée source | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab10_tree.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab11_annot.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab13_doc.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab14_review.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab15b.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab22_fix.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab25_aval.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab27_final.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab28_review.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab29_fix.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab8au.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab8c.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ab9_groups.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ts_lib.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, lib de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_CARTE_FLUX_AXES/generation/ts_trace.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/J3_MAILLONS.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, doc de travail | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/J4_LISTE.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, doc de travail | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/J5_GUIDE.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, guide de dépannage | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/RAPPORT_JUGE.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, rapport de revue | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/STRUCTURE_CIBLE.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, doc de travail | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_J2_STRUCTURE/TABLE_CORRESPONDANCE.csv | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, livrable de travail | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_J2_STRUCTURE/generation/check.log | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, log de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_J2_STRUCTURE/generation/check_table_j2.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_J2_STRUCTURE/generation/j2_table.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_J2_STRUCTURE/generation/rejeu_final.log | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, log de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T428_J2_STRUCTURE/generation/resolve_snapshot_paths.py | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, script de génération | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/revue_ds.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, revue de travail | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/revue_x.md | GARDER(DOC/WFLOW/TASKS/T428_REFACTOR_TROUBLESHOOTING/) | T428 en pause, revue liée | statut tâches: T428=⏸️
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T429_AGENT_SUPERVISOR_CAMPAGNE_FR_CONTRE_EPREUVE_V1_20261108_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, gel décidé mais statut ouvert | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/T429_AGENT_SUPERVISOR_CAMPAGNE_FR_TUNING_V1_20261108_v1.0.json | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, gel décidé mais statut ouvert | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_PLAN_REPRISE_TRANSCRIPT_ET_PLUGIN_20261108_v1.0.md | GARDER(DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/) | T429 en cours, plan de reprise | statut tâches: T429=⏳
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TESTS/T165_DESIGN_TEST_FLUX_PRG02_PRG03.md | SUPPRIMER | T165 absent catalogue, test design obsolète | statut tâches: T165=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TESTS/T199_DESIGN_TEST_CASE_AU.md | SUPPRIMER | T199 absent catalogue, test design obsolète | statut tâches: T199=?
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TESTS/T206_DESIGN_TEST_STARTUPFAIL_LOCKOUT.md | SUPPRIMER | T206 absent catalogue, test design obsolète | statut tâches: T206=?
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/T262_DESIGN_TEST_AX10_STEP_CEILING.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | T262 à faire | statut tâches: T262=⬜
DOC/WFLOW/TASKS/T306_ROTATION_PHASE/T306_PLAN_TEST_ROTATION_PHASE_SIM.md | GARDER(DOC/WFLOW/TASKS/T306_ROTATION_PHASE/) | T306 à faire | statut tâches: T306=⬜
DOC/WFLOW/TASKS/T318_SIMBENCH_PROFIL_SIMPLE/T318_DESIGN_TEST_SIMBENCH_PROFIL_SIMPLE.md | GARDER(DOC/WFLOW/TASKS/T318_SIMBENCH_PROFIL_SIMPLE/) | T318 à faire | statut tâches: T318=⬜
DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/T383_PLAN_TEST_AX15D_MODULE_BENNE_SIM.md | GARDER(DOC/WFLOW/TASKS/T383_AX15D_GRAFCET_SEMIAUTO/) | T383 à faire | statut tâches: T383=⬜
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TESTS/TXXX_BILAN_TC_COVERAGE_v1.0.md | A_VERIFIER | bilan transverse couverture TC, référence possible | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TESTS/TXXX_CAMPAGNE_CYCLE_SANS_BLOCAGE_20260922.md | A_VERIFIER | campagne essais, référence machine possible | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TESTS/TXXX_DESIGN_TEST_LOT_C4_AU_TROUBLESHOOTING.md | A_VERIFIER | design test AU/troubleshooting, référence transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TESTS/TXXX_GUIDE_TEST_RAPIDE_20260922.md | A_VERIFIER | guide test rapide, référence transverse possible | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_CONFORMITE_STANDARDS_ET_CODE_20260905_v1.0.md | A_VERIFIER | point conformité standards, référence transverse | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_DSH_RUN_ACQUISITION_SYNTHESE_IHM_20260922_v1.0.md | SUPPRIMER | journal de session orchestrate, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_DSH_RUN_TRACE_CHAINE_M1_MAINT_N2_20260922_v1.0.md | SUPPRIMER | journal de session orchestrate, tâche close | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_PLAN_ACTION_SAT_J2_20260905_v1.0.md | A_VERIFIER | plan action SAT J-2, référence mise en service | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_POINT_ANALYSE_FONCTIONNELLE_DOCS_20260905_v1.0.md | A_VERIFIER | analyse fonctionnelle, référence transverse possible | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_PREVISIONS_ORCHESTRATEUR_CYCLES_20260901_v1.0.md | SUPPRIMER | prévisions ponctuelles orchestrateur, obsolète | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_RAPPORT_CONSIGNES_DISCIPLINE_SESSION_20261103_v1.0.md | A_VERIFIER | rapport consignes agents, référence transverse possible | statut tâches: -
DOC/WFLOW/TASKS/T_TEMP (A TRIER)/TXXX_SYNTHESE_TACHES_PROJET_20260905_v1.0.md | A_VERIFIER | synthèse tâches projet, référence transverse possible | statut tâches: -
DOC/WFLOW/TASKS_ACTIVE_SUMMARY.md | GARDER(DOC/WFLOW/) | Résumé catalogue pour démarrage session | statut tâches: -
DOC/WFLOW/TASKS_ORCHESTRATOR.yaml | A_VERIFIER | Catalogue orchestrateur, statut à confirmer | statut tâches: -
DOC/WFLOW/TEMPLATE/AF_ARCHITECTURE_PROGRAMME_TEMPLATE.md | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/AF_FICHE_PRG_TEMPLATE.md | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/AF_SPEC_TEMPLATE.md | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/FB_HEADER_TEMPLATE.st | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/FB_SPEC_TEMPLATE.md | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/GVL_HEADER_TEMPLATE.st | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/MOTION_FB_HEADER_TEMPLATE.st | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/PLAN_TASK_TEMPLATE.md | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/PROGRAM_HEADER_TEMPLATE.st | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/README.md | GARDER(DOC/WFLOW/TEMPLATE/) | Index des gabarits projet | statut tâches: -
DOC/WFLOW/TEMPLATE/SKILL_BANNER_TEMPLATE.md | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TEMPLATE/TYPE_HEADER_TEMPLATE.st | GARDER(DOC/WFLOW/TEMPLATE/) | Gabarit de référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/NOTE_TECHNIQUE_AX11_D18_RETOURS_CONTACTEURS_20260923.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/PASSATION_T417_SimM3_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | T417 en pause ⏸️ | statut tâches: T417=⏸️
DOC/WFLOW/TROUBLESHOOTING/FICHES/RAPPORT_AX11_VARIANTES_20260922.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_AX10B_CONTINUITE_TRACE65_20260920.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_AX10_AX11_AX12_TRACE61_20260919.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_AX10_AX11_AX12_TRACE62_20260919.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_AX12_Arret_737m_20260915.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_AX15_SortieVersAX10_20260923.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_AX3_TIMEOUT_REBOUCLAGE_20260906.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_AlarmesCodeursAvantRearmementAU_20260907.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_BENNE_NON_REFERENCEE_ERROR02_ERROR05_20260919.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_BandeauAlarmeCyclePalier5_20260919.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_BenneOuverture_BlocageCouplage_20260905.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_ContinuiteJoystick_AX3_AX4_20260905.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_ControlWin_IO_Indefinies_20260927.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_CycleAX15_AX18_20261015.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_Cycle_Error08_TranslationP1_20260922.md | A_VERIFIER | Fiche dépannage machine, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_DefautVH0008ER_CommBypass_20260901.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_EcartContacteursVitesse_TopAscent_20260915.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_EscaladeMecaM1M2_20260915.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_FdcBasSilencieux_20260920.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_InversionTreuilM1M2_TempsMort_20260923.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_KoboldIhm_20260915.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_M1_Statique_Simulation_20260914.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_M3_FDC_Frein_RebondCapteurs_20260915.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_MAINT_COUPLE_INTERLOCK_TRACE64_20260920.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_MAINT_N2_NON_HOME_FDC_LOGICIELS_20260923.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_ManuelBoth_Impossible_20260922.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_MonteeRampePaliers_20260902.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_OMEdit_Crash_Simulation_20260927.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_PalierNot4Kobold_20260919.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_PlongeeM2DeroulementRepliAXSTAB_20260905.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_SynchroPilotageBenne_20260907.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/TROUBLESHOOTING_T262_TransitionElectromecanique_20260915.md | GARDER(DOC/WFLOW/TASKS/T262_SEUIL_FERMETURE_BENNE/) | tâche T262 ouverte ⬜ | statut tâches: T262=⬜
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_T291A_M2_Palier5_Bloque_20260915.md | SUPPRIMER | tâche T291 terminée ✅, récupérable git | statut tâches: T291=✅
DOC/WFLOW/TASKS/T327_MANUAL_BUCKET_LIMITS_PHASE_JOG/TROUBLESHOOTING_T327_RETOUR_ETAT_FONCTIONNEL_20260920.md | GARDER(DOC/WFLOW/TASKS/T327_MANUAL_BUCKET_LIMITS_PHASE_JOG/) | tâche T327 ouverte ⬜ | statut tâches: T327=⬜
DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/TROUBLESHOOTING_T334_M3_DeuxChemins_2026-09-20.md | GARDER(DOC/WFLOW/TASKS/T334_AUTO_CYCLE_M3_OVERSHOOT/) | tâche T334 ouverte ⬜ | statut tâches: T334=⬜
DOC/WFLOW/TASKS/T351_CARTOGRAPHIE_TREUILS/TROUBLESHOOTING_T351_ANNEXE_M3_TrousT334_20260921.md | GARDER(DOC/WFLOW/TASKS/T351_CARTOGRAPHIE_TREUILS/) | tâches T334 et T351 ouvertes ⬜ | statut tâches: T351=⬜
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_T352_AutoResetTransientDiag_2026-09-21.md | SUPPRIMER | tâche T352 terminée ✅, récupérable git | statut tâches: T352=✅
DOC/WFLOW/TASKS/T354_ASYMETRIE_GARDE_M1_M2/TROUBLESHOOTING_T354_ASYMETRIE_GARDE_M1_M2_20260921.md | GARDER(DOC/WFLOW/TASKS/T354_ASYMETRIE_GARDE_M1_M2/) | tâche T354 ouverte ⬜ | statut tâches: T354=⬜
DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/TROUBLESHOOTING_T367_REARMEMENT_ACQUITTEMENT_20260921.md | GARDER(DOC/WFLOW/TASKS/T367_REARMEMENT_ACQUITTEMENT/) | tâche T367 ouverte ⬜ | statut tâches: T367=⬜
DOC/WFLOW/TASKS/T369_DeadlockRearmementSimu/TROUBLESHOOTING_T369_DEADLOCK_REARMEMENT_SIMU_20260921.md | GARDER(DOC/WFLOW/TASKS/T369_DeadlockRearmementSimu/) | tâche T369 ouverte ⬜ | statut tâches: T369=⬜
DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/TROUBLESHOOTING_T370_DISCORDANCE_CONTACTEURS_20260921.md | GARDER(DOC/WFLOW/TASKS/T370_MATRICE_DISCORDANCES_CONTACTEURS/) | tâche T370 ouverte ⬜ | statut tâches: T370=⬜
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/TROUBLESHOOTING_T417_SimM3_Arret_20261029.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | tâche T417 en pause ⏸️ | statut tâches: T417=⏸️
DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/TROUBLESHOOTING_T417_TRACE94_20261030.md | GARDER(DOC/WFLOW/TASKS/T417_SIMULATION_M3_REALISTE/) | tâche T417 en pause ⏸️ | statut tâches: T417=⏸️
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_TREUILS_JoystickContacteur_20260921.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_Temporisation800ms_InversionTreuils_20260923.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_TrouAX10_AX11_SiteVsBureau_20260922.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_TwinBenchPrepareSansRapport_20260927.md | SUPPRIMER | TwinBench gelé, tâche non ouverte | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_WINCHSEL_M2_OFFSET_20260906.md | A_VERIFIER | fiche dépannage sujet machine, référence transverse possible | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/GUIDE_Troubleshooting.md | A_VERIFIER | guide de référence transverse encore utile | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/README.md | A_VERIFIER | README de dossier, référence transverse | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/TEMPLATE_Troubleshooting.md | A_VERIFIER | template de référence transverse encore utile | statut tâches: -
DOC/WFLOW/TROUBLESHOOTING/TROUBLESHOOTING_T336_CycleHoming_Graphe7_2026-09-20.md | SUPPRIMER | tâche T336 terminée ✅, récupérable git | statut tâches: T336=✅
DOC/WFLOW/TASKS/T338_SIM_ENCODER_FLOOR/TROUBLESHOOTING_T338_PositionM2_Figee_2026-09-20.md | GARDER(DOC/WFLOW/TASKS/T338_SIM_ENCODER_FLOOR/) | tâche T338 ouverte ⬜ | statut tâches: T338=⬜
