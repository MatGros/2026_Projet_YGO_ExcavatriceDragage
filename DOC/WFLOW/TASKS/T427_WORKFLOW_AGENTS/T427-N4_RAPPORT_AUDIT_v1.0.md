# T427-N4 — Rapport d'Audit : Cohérence documentation projet et standards (v1.0)

> **Statut** : M1 (Audit en lecture seule) — 2026-12-08  
> **Périmètre** : `DOC/STDS/**`, `DOC/README.md`, `DOC/VERSION_HISTORY.md`, `DOC/DIA/**`, `DOC/WFLOW/TEMPLATE/**`  
> **Base de départ** : `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427-N2_REVUE_AF_STDS_20261205_v0.1.md`  
> **Note** : Aucune modification effectuée sur le dépôt. Aucune commande shell exécutée.

---

## 1. Constats prioritaires — Sécurité machine (BLOQUANT)

### N4-01 — Contradiction sur l'ordre `Enable` / `RETURN` vs `Reset` inconditionnel (C03 de T427-N2)
- **Gravité** : BLOQUANT (sécurité machine : acquittement des défauts)
- **Fichier A** : `DOC/STDS/CODE_QUALITY_STANDARDS.md:410-411`
  - Citation : *"Reset : toujours effectif, jamais conditionné (§9) — front R_TRIG, agit même Enable=FALSE."*
- **Fichier B** : `DOC/STDS/CODE_QUALITY_STANDARDS.md:742` (et `:569-570`)
  - Citation : *"R8 | Porte d'initialisation en tête de FB (`NOT Enable OR NOT PowerContactorEngaged`) : sorties sûres, retour à la première étape (jamais intermédiaire), `RETURN` immédiat."*
- **Confrontation au code** :
  - Respecté dans `CODE/A_COMMUN/FB_FaultCore.st:38-43` : le traitement du front `Reset` (`ResetEdge(CLK := Reset)`) est exécuté en `§1` sans conditionnement par `Enable`, avant les sections `§2` et `§3` conditionnées par `IF Enable THEN`.
  - En revanche, l'application littérale de la règle R8 (`RETURN` immédiat en tête de FB sur `NOT Enable OR NOT PowerContactorEngaged`) court-circuiterait le traitement du `Reset` dans tout FB séquenceur qui placerait R8 avant le `Reset`.
- **Résolution proposée** :
  - Dans `DOC/STDS/CODE_QUALITY_STANDARDS.md:569-570` et `:742` (R8), préciser explicitement que le traitement du front `Reset` (ou l'appel à `FB_FaultCore`) doit être exécuté **avant** le `RETURN` de la porte d'initialisation, afin de garantir que `Reset` reste effectif même lorsque `Enable = FALSE`.

---

## 2. Constats majeurs (MAJEUR)

### N4-02 — `DOC/VERSION_HISTORY.md` arrêté au 2026-10-29 (AC4)
- **Gravité** : MAJEUR
- **Fichier A** : `DOC/VERSION_HISTORY.md:10-12`
  - Citation : *"## 2026-10 / - 2026-10-29 · SIMU_T421_20261029..."* (aucune entrée pour novembre 2026).
- **Fichier B** : `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/CONTRACTS/TASK_CONTRACT_T427-N4.yaml:34-36` (AC4)
  - Citation : *"VERSION_HISTORY.md comporte les jalons de novembre 2026 jusqu'au programme v0.7.49_MES_FinDeJournee_20261118 (commit 3ab2e958), au format une ligne par jalon."*
- **Confrontation au code** : non applicable (journal historique `DOC/VERSION_HISTORY.md`).
- **Résolution proposée** :
  - Ajouter la section `## 2026-11` en tête de `DOC/VERSION_HISTORY.md` avec les jalons de novembre 2026 jusqu'à `v0.7.49_MES_FinDeJournee_20261118` (`3ab2e958`), au format une ligne par jalon.

### N4-03 — Contradiction de statut sur `FB_Input` (C06 de T427-N2)
- **Gravité** : MAJEUR
- **Fichier A** : `DOC/STDS/CODE_QUALITY_STANDARDS.md:741`
  - Citation : *"R7 | FB_Edge (nouveau, sans lien avec FB_Input retiré §10)..."*
- **Fichier B** : `DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:584`
  - Citation : lien vers `FB_Input_v1.2.md` (fichier absent) avec mention *"déprécié, non supprimé"*.
- **Confrontation au code** : non applicable (le statut documentaire doit refléter la réalité du dépôt ; voir `SIGNALEMENTS_T427-N5`).
- **Résolution proposée** :
  - Conserver la mention `FB_Input retiré` dans `CODE_QUALITY_STANDARDS.md:741` si le retrait est confirmé, et signaler à `T427-N5` de mettre à jour `AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:584`.

### N4-04 — Chaîne de génération du bundle décrite différemment de l'outil courant (C13 de T427-N2)
- **Gravité** : MAJEUR
- **Fichier A** : `DOC/STDS/GUIDES/GUIDE_GATES_ET_TESTS_v1.2.md:147` et `:154-156`
  - Citation : *"build_bundle.py | Agrège les XML granulaires en un bundle... cible : lit CODE_XML/, écrit CODE_XML/CODE_Bundle.xml"*
- **Fichier B** : `TOOLS/AGENT_WORKFLOW/scripts/generate_codesys_bundle.py:65-75` (cité par T427-N2 C13)
  - Citation : `generate_codesys_bundle.py` génère le bundle directement via `generator.cli` avec `--code-dir` et `--bundle`, puis produit le granulaire séparément.
- **Confrontation au code** : non applicable (outillage `TOOLS/`).
- **Résolution proposée** :
  - Clarifier dans `DOC/STDS/GUIDES/GUIDE_GATES_ET_TESTS_v1.2.md:147,154-161` que l'outil actif utilisé en CI/workflow est `generate_codesys_bundle.py` (et `generate_codesys_diff_bundle.py`), en distinguant clairement l'état actuel de la cible `build_bundle.py`.

### N4-05 — Audit daté rangé parmi les standards actifs avec liens `file:///C:/_MGS/...` non portables
- **Gravité** : MAJEUR
- **Fichier A** : `DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:1-16`
  - Citation : *"AUDIT & CARTOGRAPHIE STATIQUE DES STRUCTURES, ENUMS ET MAPPINGS CODESYS... snapshot figé — post-T164-3, 2026-08-27"*
- **Fichier B** : `DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:49-100` (et lignes 160, 162, 163, 394, 725, 755, 766, 871, 875, 880, 889, 898, 899, 939, 940 — 20 liens `file:///C:/_MGS/...` absents relevés par T427-N2 Annexe A)
  - Citation : `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/...`
- **Confrontation au code** : non applicable (document d'audit statique daté du 2026-08-27, antérieur à `T164-5` et aux renommages ultérieurs).
- **Résolution proposée** :
  - Soit archiver `DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md` dans `ARCHIVES/Doc/AUDITS/` (après vérification des liens entrants), soit corriger les liens `file:///C:/_MGS/...` en liens relatifs si le document doit rester dans `DOC/STDS/`.

---

## 3. Constats mineurs — Liens morts dans `DOC/STDS/` (MINEUR)

### N4-06 — Liens relatifs cassés dans `GUIDE_CONFIGURATION_IDE_CODESYS_v1.0.md`
- **Gravité** : MINEUR
- **Fichier A** : `DOC/STDS/GUIDES/GUIDE_CONFIGURATION_IDE_CODESYS_v1.0.md:141-143`
- **Fichier B** : `DOC/STDS/CODE_QUALITY_STANDARDS.md`, `DOC/STDS/NAMING_CONVENTION.md` (cibles existantes à la racine/parent, mais référencées depuis `DOC/STDS/GUIDES/` comme `DOC/STDS/...`), et `DOC/WFLOW/CONTRACTS/TASK_CONTEXT_20260814_REGIONS_PRAGMA_PROJECT.yaml` (absent).
- **Confrontation au code** : non applicable.
- **Résolution proposée** : Corriger les chemins relatifs (`../CODE_QUALITY_STANDARDS.md`, `../NAMING_CONVENTION.md`) et retirer ou actualiser le lien vers le contrat YAML absent.

### N4-07 — Liens relatifs cassés dans `GUIDE_TEST_HEADLESS_CODESYS_v1.0.md`
- **Gravité** : MINEUR
- **Fichier A** : `DOC/STDS/GUIDES/GUIDE_TEST_HEADLESS_CODESYS_v1.0.md:187-189`
- **Fichier B** : `DOC/STDS/GUIDES/GUIDE_GATES_ET_TESTS_v1.2.md`, `TOOLS/PLC_CSV_SNAPSHOT/codesys_console/T423_IHM/`, `AGENTS.md` (cibles présentes depuis la racine du dépôt, mais résolues relativement depuis `DOC/STDS/GUIDES/`).
- **Confrontation au code** : non applicable.
- **Résolution proposée** : Corriger les chemins relatifs (`GUIDE_GATES_ET_TESTS_v1.2.md`, `../../../TOOLS/PLC_CSV_SNAPSHOT/codesys_console/T423_IHM/`, `../../../AGENTS.md`).

### N4-08 — Liens morts vers `AUDITS/REX_Nommage_v1.0.md` dans `NAMING_CONVENTION.md` (C10 de T427-N2)
- **Gravité** : MINEUR
- **Fichier A** : `DOC/STDS/NAMING_CONVENTION.md:401` (et `:532`, `:655`)
  - Citation : ``[`ARCHIVES/Doc/AUDITS/REX_Nommage_v1.0.md`](AUDITS/REX_Nommage_v1.0.md)``
- **Fichier B** : `DOC/STDS/AUDITS/REX_Nommage_v1.0.md` (absent).
- **Confrontation au code** : non applicable.
- **Résolution proposée** : Pointer vers `../../ARCHIVES/Doc/AUDITS/REX_Nommage_v1.0.md` si le fichier existe dans `ARCHIVES/`, ou retirer le lien mort.

---

## 4. SIGNALEMENTS_T427-N5

Les points suivants relèvent de `DOC/AF/**` (périmètre interdit à `T427-N4`) et sont transmis à `T427-N5` :
1. **Sécurité machine — Butées M3 (`AF_Partie-11`)** : `FB_Safety_Translation_v1.1.md:189,215-216` (coupure immédiate) vs `AF_Partie-11_Fonction_Translation_v2.4.md:348-351` (escalade 2,5 s / 5 s) — déjà identifié en `C01` de `T427-N2`.
2. **Permits M3 (`AF_Partie-11`)** : `FB_Safety_Translation_v1.1.md:165-175` vs `AF_Partie-11_Fonction_Translation_v2.4.md:331-342` — déjà identifié en `C02` de `T427-N2`.
3. **Statut `FB_Input` (`AF_Partie-06`)** : `AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:584` mentionne `FB_Input_v1.2.md` comme *"déprécié, non supprimé"* alors que le fichier est absent et que `CODE_QUALITY_STANDARDS.md:741` le déclare *"retiré"* — déjà identifié en `C06` de `T427-N2`.
