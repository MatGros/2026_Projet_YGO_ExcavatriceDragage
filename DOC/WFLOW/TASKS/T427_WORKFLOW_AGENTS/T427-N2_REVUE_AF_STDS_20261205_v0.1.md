# T427-N2 — Revue AF/STDS M1 — 2026-12-05 v0.1

ADVISORY — revue documentaire seulement. Aucune spec réécrite, aucun fichier supprimé, aucun défaut du programme automate prétendu démontré par cette revue. Les absences sont des constats du disque/index courant ; sans historique Git interrogé, elles ne prouvent pas à elles seules une suppression passée.

## Périmètre et méthode

74 fichiers Markdown AF/STDS lus/scannés, plus les deux ressources non Markdown gardées (image AF, PDF STDS) inventoriées sans revue visuelle. Liens Markdown et attributs HTML href/src locaux résolus depuis le dossier du document ; ancres et URL réseau non vérifiées. Les file:/// sont résolus comme chemins absolus, pas comme chemins relatifs. Statistiques brutes du scanner (relecture finale des sources et cibles) : 428 occurrences locales contrôlées, 69 absentes, dont 20 file:/// et 6 dont la cible existe seulement en prenant la racine du dépôt comme base. Ce scanner n’est pas G340 ; aucun verdict G340 annoncé.

Références : contrat T427-N2, R2 et AC2 ; DOC/README.md:10, :65 et :84 sur versions/références ; standards de qualité et AF03 pour les contradictions. Toutes les lignes citées sont celles relues pendant cette session ; les sources ont été réactualisées après détection d’éditions concurrentes. Les fichiers sources sont empreintés en annexe.

## Dix constats prioritaires

### C01 — Butées M3 : coupure immédiate ou escalade 2,5 s / 5 s

- DOC/AF/AF_Partie-11_Fonction_Translation/FB_Safety_Translation_v1.1.md:189 : bit 6 « Butée extrême » instantané ; :215-216 : ce bit entre dans SafeStop et PowerCutOff.
- DOC/AF/AF_Partie-11_Fonction_Translation_v2.4.md:348-351 : arrêt directionnel initial sans coupure, SafeStop à 2,5 s puis PowerCutOff à 5 s.

Impact : Contradiction documentaire sur la réponse physique au même événement. Le chapô et la fiche doivent distinguer explicitement les cas si leurs conditions diffèrent. Aucune conclusion sur le PLC courant sans audit dédié.

Suite proposée : Faire arbitrer la règle métier des butées avant toute future édition de code ; conserver les deux documents.

### C02 — Permits M3 : affichage seulement ou commande réellement câblée

- DOC/AF/AF_Partie-11_Fonction_Translation/FB_Safety_Translation_v1.1.md:165-175 : sorties TremiePermit/MaintenancePermit, projection display ; consommation mouvement présentée au futur.
- DOC/AF/AF_Partie-11_Fonction_Translation_v2.4.md:331-342 : sorties TremieLimitClear/MaintenanceLimitClear, permis effectifs dans PRG_05, enforcement déjà câblé en VAR_INPUT de FB_Translation.

Impact : Noms d’interface, propriétaire du calcul et statut de la consommation ne concordent pas. Une future intervention peut suivre la mauvaise frontière safety/commande.

Suite proposée : Aligner la fiche sur le contrat métier arbitré, dans une tâche ultérieure ; pas de réécriture en M1.

### C03 — Reset inconditionnel contre gate initial avec RETURN

- DOC/STDS/CODE_QUALITY_STANDARDS.md:569-570 : gates avant le Reset.
- DOC/STDS/CODE_QUALITY_STANDARDS.md:742 : NOT Enable OR NOT PowerContactorEngaged en tête de FB avec RETURN immédiat.
- DOC/STDS/CODE_QUALITY_STANDARDS.md:410-411 : Reset toujours effectif, même Enable=FALSE ; DOC/AF/AF_Partie-03_Contrats_Composants_v2.3.md:254-255 : jamais conditionné par un état externe.

Impact : Appliquée littéralement, la combinaison ordre + RETURN peut empêcher le traitement du Reset. C’est une contradiction du gabarit documentaire, pas un défaut PLC démontré.

Suite proposée : Préciser l’ordre et la portée du traitement Reset dans le standard lors d’un lot approuvé.

### C04 — Deux versions Homing actives

- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Homing_v1.1.md:1-5 : v1.1, ancien chapô v2.2.
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Homing_v1.2.md:1-6 et :27-30 : v1.2, référentiel centre-plage F09.08.

Impact : Deux fiches du même composant peuvent être prises comme référence ; v1.2 ajoute une contrainte matérielle importante. R2 : v1.1 proposée SUPPRIMER, v1.2 GARDER.

Suite proposée : Visa sur le retrait de v1.1 uniquement, sans modifier la spec ni importer dans CODESYS.

### C05 — Deux versions joystick simulé et renvoi conservé vers l’ancienne

- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.0.md:1 et :44-51 : forçage libre des sorties/brut bouton.
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.1.md:1 et :97-111 : nouveaux gestes, stimuli d’entrée et catalogue des TC repris/étendu.
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_SimBench_v1.0.md:106 : référence textuelle à FB_Sim_Joystick_v1.0.md.

Impact : R2 propose le retrait de v1.0, mais ce renvoi textuel deviendrait cassé après suppression. Il échappe au seul contrôle des liens Markdown.

Suite proposée : Ne pas appliquer le retrait sans traiter le renvoi dans un périmètre explicitement autorisé en phase 2 ; v1.1 reste la référence la plus haute.

### C06 — FB_Input déclaré « non supprimé » mais fichier absent

- DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:584 : lien FB_Input_v1.2.md et mention « déprécié, non supprimé ».
- DOC/STDS/CODE_QUALITY_STANDARDS.md:741 : FB_Input « retiré ».

Impact : Contradiction de statut et lien mort vers DOC/AF/AF_Partie-06_Fonction_Acquisition_Qualification_IO/FB_Input_v1.2.md (fs.stat : absent). L’historique Git de suppression n’a pas pu être interrogé.

Suite proposée : Réconcilier la mention de retrait avec la décision existante ; ne pas recréer une spec à partir d’une supposition.

### C07 — Diagnostic EtherCAT : fiche annoncée absente ; Heartbeat : mauvaise version

- DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.4.md:100 : FB_Diag_Ethercat_v1.0.md absent.
- DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.4.md:101 : FB_Diag_IhmHeartbeat_v1.0.md absent, alors que FB_Diag_IhmHeartbeat_v1.1.md est suivi.

Impact : Le tableau de composition ne permet pas de retrouver le contrat annoncé pour EtherCAT ; un second lien est resté à l’ancienne version.

Suite proposée : Identifier la décision de retrait/migration EtherCAT et actualiser les références après visa, sans inventer le contenu manquant.

### C08 — Chapô sécurité AU vers une version absente

- DOC/AF/AF_Partie-01_Analyse_Fonctionnelle_v2.1.md:145, :319 et :404 : lien FB_Safety_EmergencyManagement_v1.2.md absent.
- DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:1 : seule fiche AU suivie de ce nom, version 1.4.

Impact : La référence de sécurité principale renvoie trois fois vers un fichier manquant, malgré la présence de la fiche plus récente.

Suite proposée : Remplacer les renvois dans un lot documentaire autorisé, après vérifier la sémantique du chapitre visé.

### C09 — Chemins relatifs sortant du dépôt ou mauvais parent

- DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:67 : ../../../../CODE/... remonte un niveau au-dessus du dépôt ; même défaut FB_Joystick_v1.0.md:5.
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_Bucket_v1.0.md:3 et FB_Safety_Winch_v1.0.md:3 : chapô cherché dans le sous-dossier au lieu de son parent.

Impact : Les fichiers cibles peuvent exister dans le dépôt et rester inaccessibles via les liens. Ne pas confondre cette erreur avec une suppression de source.

Suite proposée : Corriger seulement la résolution relative lors d’un lot autorisé ; aucun accès au contenu CODE nécessaire pour constater le chemin faux.

### C10 — Renvois historiques et diagnostic vers des documents absents

- DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.4.md:289 : ../WFLOW/ETUDES/T428_J2_STRUCTURE/STRUCTURE_CIBLE.md absent.
- DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:73 et :79 : anciens sous-composants ARCHIVES/Code/AU absents ; DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:898-899 reprend ces fichiers.
- DOC/STDS/NAMING_CONVENTION.md:401, :532 et :655 : AUDITS/REX_Nommage_v1.0.md absent.

Impact : Traçabilité interrompue ; absence observée, date/auteur de suppression non établis. La référence WFLOW peut être concernée par N1 : aucune intervention de cette session.

Suite proposée : Signaler au coordinateur, vérifier les destinations décidées par N1 et l’historique après restauration de Git.


## Autres décalages établis

- C11 — DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:581 indique une architecture cible de 7 POU ; DOC/AF/AF_Partie-02_Architecture_Programme_v3.2.md:559 indique 6 POU actifs après absorption d’Inputs. Mettre à jour la description lors d’un lot documentaire autorisé ; le tableau AF02 reste la source annoncée par DOC/README.md.
- C12 — DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:689-705 présente encore un plan à valider avec agrégation côté Safety ; DOC/AF/AF_Partie-02_Architecture_Programme_v3.2.md:223 et :468 attribue l’agrégation finale à Outputs. C’est une proposition ancienne à identifier clairement comme telle, pas la preuve d’une contradiction de câblage actuel.
- C13 — DOC/STDS/GUIDES/GUIDE_GATES_ET_TESTS_v1.2.md:147 et :154-155 décrit un bundle agrégé à partir du granulaire ; TOOLS/AGENT_WORKFLOW/scripts/generate_codesys_bundle.py:65-75 lance generator.cli directement avec --code-dir et --bundle, puis produit le granulaire séparément à :85-90. Le guide décrit une chaîne différente de l’outil courant ; aucun générateur n’a été exécuté ici.

## Versions multiples et suppression proposée

- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Homing_v1.2.md:1 / DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Homing_v1.1.md:1 — R2 : version numérique la plus haute gardée, ancienne proposée au retrait.
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.1.md:1 / DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.0.md:1 — R2 : version numérique la plus haute gardée, ancienne proposée au retrait.

Le contrôle des références textuelles depuis les AF/STDS a également repéré le renvoi SimBench C05. Aucune suppression de version n’est effective ; AC6 devra être vérifié après visa et mise à jour des références autorisées.

## Annexe A — toutes les cibles locales absentes

Chaque ligne est un constat de résolution (occurrence, pas nombre de fichiers distincts). « Cible racine présente » signifie chemin relatif Markdown erroné, pas document supprimé. Les anciennes versions proposées au retrait restent incluses dans cet état avant nettoyage.

1. DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:67 → `../../../../CODE/B_AU_SECURITE/FB_Safety_EmergencyManagement.st` ; résolution `../CODE/B_AU_SECURITE/FB_Safety_EmergencyManagement.st` : ABSENT.
2. DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:73 → `../../../../ARCHIVES/Code/AU/FB_Safety_EmergencyManagementLogic_v2.1_OLD.st` ; résolution `../ARCHIVES/Code/AU/FB_Safety_EmergencyManagementLogic_v2.1_OLD.st` : ABSENT.
3. DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:79 → `../../../../ARCHIVES/Code/AU/FB_Safety_EmergencyManagementOutput_v2.1_OLD.st` ; résolution `../ARCHIVES/Code/AU/FB_Safety_EmergencyManagementOutput_v2.1_OLD.st` : ABSENT.
4. DOC/AF/AF_Partie-01_Analyse_Fonctionnelle_v2.1.md:145 → `AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.2.md` ; résolution `DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.2.md` : ABSENT.
5. DOC/AF/AF_Partie-01_Analyse_Fonctionnelle_v2.1.md:319 → `AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.2.md` ; résolution `DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.2.md` : ABSENT.
6. DOC/AF/AF_Partie-01_Analyse_Fonctionnelle_v2.1.md:404 → `AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.2.md` ; résolution `DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.2.md` : ABSENT.
7. DOC/AF/AF_Partie-02_Architecture_Programme/AF_Fiche_PRG_05_Translation_v1.0.md:28 → `../AF_Partie-11_Fonction_Translation_v2.3.md` ; résolution `DOC/AF/AF_Partie-11_Fonction_Translation_v2.3.md` : ABSENT.
8. DOC/AF/AF_Partie-04_Mode_SemiAuto_Sequenceur_v2.3.md:362 → `AF_Partie-14_Fonction_Troubleshooting_v1.3.md` ; résolution `DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.3.md` : ABSENT.
9. DOC/AF/AF_Partie-04_Mode_SemiAuto_Sequenceur_v2.3.md:363 → `DOC/STDS/GUIDES/GUIDE_SEQUENCEUR_v1.2.md` ; résolution `DOC/AF/DOC/STDS/GUIDES/GUIDE_SEQUENCEUR_v1.2.md` : ABSENT ; cible présente depuis la racine du dépôt.
10. DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:584 → `AF_Partie-06_Fonction_Acquisition_Qualification_IO/FB_Input_v1.2.md` ; résolution `DOC/AF/AF_Partie-06_Fonction_Acquisition_Qualification_IO/FB_Input_v1.2.md` : ABSENT.
11. DOC/AF/AF_Partie-06_Fonction_Acquisition_Qualification_IO/FB_Acquisition_Preflight_v1.3.md:171 → `../AF_Partie-14_Fonction_Troubleshooting_v1.3.md` ; résolution `DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.3.md` : ABSENT.
12. DOC/AF/AF_Partie-08_Fonction_Joystick/FB_Joystick_v1.0.md:5 → `../../../../CODE/D_JOYSTICK/FB_Joystick.st` ; résolution `../CODE/D_JOYSTICK/FB_Joystick.st` : ABSENT.
13. DOC/AF/AF_Partie-09_Fonction_Encoder/FB_EncoderReliability_v1.0.md:3 → `../AF_Partie-09_Fonction_Encoder_v2.2.md` ; résolution `DOC/AF/AF_Partie-09_Fonction_Encoder_v2.2.md` : ABSENT.
14. DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Abs_v1.1.md:3 → `../AF_Partie-09_Fonction_Encoder_v2.2.md` ; résolution `DOC/AF/AF_Partie-09_Fonction_Encoder_v2.2.md` : ABSENT.
15. DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Homing_v1.1.md:3 → `../AF_Partie-09_Fonction_Encoder_v2.2.md` ; résolution `DOC/AF/AF_Partie-09_Fonction_Encoder_v2.2.md` : ABSENT.
16. DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Safety_v1.1.md:3 → `../AF_Partie-09_Fonction_Encoder_v2.2.md` ; résolution `DOC/AF/AF_Partie-09_Fonction_Encoder_v2.2.md` : ABSENT.
17. DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Scale_v1.1.md:3 → `../AF_Partie-09_Fonction_Encoder_v2.2.md` ; résolution `DOC/AF/AF_Partie-09_Fonction_Encoder_v2.2.md` : ABSENT.
18. DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_SpeedMeasure_v1.1.md:3 → `../AF_Partie-09_Fonction_Encoder_v2.2.md` ; résolution `DOC/AF/AF_Partie-09_Fonction_Encoder_v2.2.md` : ABSENT.
19. DOC/AF/AF_Partie-10_Fonction_Winch/FB_Bucket_v1.0.md:3 → `AF_Partie-10_Fonction_Winch_v2.1.md` ; résolution `DOC/AF/AF_Partie-10_Fonction_Winch/AF_Partie-10_Fonction_Winch_v2.1.md` : ABSENT.
20. DOC/AF/AF_Partie-10_Fonction_Winch/FB_Safety_Winch_v1.0.md:3 → `AF_Partie-10_Fonction_Winch_v2.1.md` ; résolution `DOC/AF/AF_Partie-10_Fonction_Winch/AF_Partie-10_Fonction_Winch_v2.1.md` : ABSENT.
21. DOC/AF/AF_Partie-10_Fonction_Winch/FB_SyncContactor_v1.0.md:5 → `../../../../CODE/H_TREUILS_BENNE/FB_SyncContactor.st` ; résolution `../CODE/H_TREUILS_BENNE/FB_SyncContactor.st` : ABSENT.
22. DOC/AF/AF_Partie-10_Fonction_Winch/FB_WinchOutputInterlock_v1.0.md:3 → `AF_Partie-10_Fonction_Winch_v2.1.md` ; résolution `DOC/AF/AF_Partie-10_Fonction_Winch/AF_Partie-10_Fonction_Winch_v2.1.md` : ABSENT.
23. DOC/AF/AF_Partie-10_Fonction_Winch/FB_WinchStepShaper_v1.0.md:5 → `../../../../CODE/H_TREUILS_BENNE/FB_WinchStepShaper.st` ; résolution `../CODE/H_TREUILS_BENNE/FB_WinchStepShaper.st` : ABSENT.
24. DOC/AF/AF_Partie-10_Fonction_Winch/FB_WinchSync_v1.1.md:3 → `AF_Partie-10_Fonction_Winch_v2.1.md` ; résolution `DOC/AF/AF_Partie-10_Fonction_Winch/AF_Partie-10_Fonction_Winch_v2.1.md` : ABSENT.
25. DOC/AF/AF_Partie-11_Fonction_Translation/FB_Safety_Translation_v1.1.md:3 → `../AF_Partie-11_Fonction_Translation_v2.3.md` ; résolution `DOC/AF/AF_Partie-11_Fonction_Translation_v2.3.md` : ABSENT.
26. DOC/AF/AF_Partie-11_Fonction_Translation/FB_TranslationOutputInterlock_v1.1.md:3 → `../AF_Partie-11_Fonction_Translation_v2.3.md` ; résolution `DOC/AF/AF_Partie-11_Fonction_Translation_v2.3.md` : ABSENT.
27. DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_PositionDecoder_v1.1.md:3 → `../AF_Partie-11_Fonction_Translation_v2.3.md` ; résolution `DOC/AF/AF_Partie-11_Fonction_Translation_v2.3.md` : ABSENT.
28. DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_PositionEstimator_v1.0.md:5 → `../../../../CODE/I_TRANSLATION/FB_Translation_PositionEstimator.st` ; résolution `../CODE/I_TRANSLATION/FB_Translation_PositionEstimator.st` : ABSENT.
29. DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_PositionEstimator_v1.0.md:250 → `FB_Translation_PositionDecoder_v1.0.md` ; résolution `DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_PositionDecoder_v1.0.md` : ABSENT.
30. DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_v1.1.md:3 → `../AF_Partie-11_Fonction_Translation_v2.3.md` ; résolution `DOC/AF/AF_Partie-11_Fonction_Translation_v2.3.md` : ABSENT.
31. DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_IhmHeartbeat_v1.1.md:6 → `../AF_Partie-12_Fonction_Diagnostic_v1.3.md` ; résolution `DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.3.md` : ABSENT.
32. DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_IhmHeartbeat_v1.1.md:69 → `../AF_Partie-12_Fonction_Diagnostic_v1.3.md` ; résolution `DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.3.md` : ABSENT.
33. DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.4.md:100 → `AF_Partie-12_Fonction_Diagnostic/FB_Diag_Ethercat_v1.0.md` ; résolution `DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_Ethercat_v1.0.md` : ABSENT.
34. DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.4.md:101 → `AF_Partie-12_Fonction_Diagnostic/FB_Diag_IhmHeartbeat_v1.0.md` ; résolution `DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_IhmHeartbeat_v1.0.md` : ABSENT.
35. DOC/AF/AF_Partie-13_Fonction_Simulation_v2.5.md:426 → `AF_Partie-03_Contrats_Composants_v2.2.md` ; résolution `DOC/AF/AF_Partie-03_Contrats_Composants_v2.2.md` : ABSENT.
36. DOC/AF/AF_Partie-13_Fonction_Simulation_v2.5.md:427 → `AF_Partie-11_Fonction_Translation_v2.3.md` ; résolution `DOC/AF/AF_Partie-11_Fonction_Translation_v2.3.md` : ABSENT.
37. DOC/AF/AF_Partie-13_Fonction_Simulation_v2.5.md:428 → `AF_Partie-14_Fonction_Troubleshooting_v1.3.md` ; résolution `DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.3.md` : ABSENT.
38. DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.4.md:181 → `AF_Partie-01_Securite_et_Arrets_v2.4.md` ; résolution `DOC/AF/AF_Partie-01_Securite_et_Arrets_v2.4.md` : ABSENT.
39. DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.4.md:287 → `AF_Partie-13_Fonction_Simulation_v2.4.md` ; résolution `DOC/AF/AF_Partie-13_Fonction_Simulation_v2.4.md` : ABSENT.
40. DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.4.md:289 → `../WFLOW/ETUDES/T428_J2_STRUCTURE/STRUCTURE_CIBLE.md` ; résolution `DOC/WFLOW/ETUDES/T428_J2_STRUCTURE/STRUCTURE_CIBLE.md` : ABSENT.
41. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:67 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_ChainDredgingAssist.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_ChainDredgingAssist.st` : ABSENT ; lien absolu file:/// non portable.
42. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:89 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistCfg.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistCfg.st` : ABSENT ; lien absolu file:/// non portable.
43. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:90 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistCmd.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistCmd.st` : ABSENT ; lien absolu file:/// non portable.
44. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:91 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistHMI.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistHMI.st` : ABSENT ; lien absolu file:/// non portable.
45. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:92 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistState.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistState.st` : ABSENT ; lien absolu file:/// non portable.
46. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:160 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_CycleStep.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_CycleStep.st` : ABSENT ; lien absolu file:/// non portable.
47. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:162 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_DiveSearchState.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_DiveSearchState.st` : ABSENT ; lien absolu file:/// non portable.
48. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:163 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_ExtractionAssistState.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_ExtractionAssistState.st` : ABSENT ; lien absolu file:/// non portable.
49. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:394 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistState.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_TYPES/5_ASSISTANCE_DRAGAGE/ST_DredgingAssistState.st` : ABSENT ; lien absolu file:/// non portable.
50. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:725 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_CycleStep.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_CycleStep.st` : ABSENT ; lien absolu file:/// non portable.
51. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:755 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_DiveSearchState.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_DiveSearchState.st` : ABSENT ; lien absolu file:/// non portable.
52. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:766 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_ExtractionAssistState.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/_TYPES/E_ExtractionAssistState.st` : ABSENT ; lien absolu file:/// non portable.
53. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:871 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_BRIDGES/FB_CfgPersistBridge_DredgingAssistCfg.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/J_SUPERVISION/_BRIDGES/FB_CfgPersistBridge_DredgingAssistCfg.st` : ABSENT ; lien absolu file:/// non portable.
54. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:875 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_Cycle.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_Cycle.st` : ABSENT ; lien absolu file:/// non portable.
55. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:880 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_DiveSearch.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_DiveSearch.st` : ABSENT ; lien absolu file:/// non portable.
56. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:889 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_ExtractionAssist.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_ExtractionAssist.st` : ABSENT ; lien absolu file:/// non portable.
57. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:898 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/ARCHIVES/Code/AU/FB_Safety_EmergencyManagementLogic_v2.1_OLD.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/ARCHIVES/Code/AU/FB_Safety_EmergencyManagementLogic_v2.1_OLD.st` : ABSENT ; lien absolu file:/// non portable.
58. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:899 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/ARCHIVES/Code/AU/FB_Safety_EmergencyManagementOutput_v2.1_OLD.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/ARCHIVES/Code/AU/FB_Safety_EmergencyManagementOutput_v2.1_OLD.st` : ABSENT ; lien absolu file:/// non portable.
59. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:939 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_DiveSearch.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_DiveSearch.st` : ABSENT ; lien absolu file:/// non portable.
60. DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md:940 → `file:///C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_ExtractionAssist.st` ; résolution `C:/_MGS/DEV/2026_Projet_YGO_ExcavatriceDragage/CODE/G_CYCLE/FB_ExtractionAssist.st` : ABSENT ; lien absolu file:/// non portable.
61. DOC/STDS/GUIDES/GUIDE_CONFIGURATION_IDE_CODESYS_v1.0.md:141 → `DOC/STDS/CODE_QUALITY_STANDARDS.md` ; résolution `DOC/STDS/GUIDES/DOC/STDS/CODE_QUALITY_STANDARDS.md` : ABSENT ; cible présente depuis la racine du dépôt.
62. DOC/STDS/GUIDES/GUIDE_CONFIGURATION_IDE_CODESYS_v1.0.md:142 → `DOC/STDS/NAMING_CONVENTION.md` ; résolution `DOC/STDS/GUIDES/DOC/STDS/NAMING_CONVENTION.md` : ABSENT ; cible présente depuis la racine du dépôt.
63. DOC/STDS/GUIDES/GUIDE_CONFIGURATION_IDE_CODESYS_v1.0.md:143 → `DOC/WFLOW/CONTRACTS/TASK_CONTEXT_20260814_REGIONS_PRAGMA_PROJECT.yaml` ; résolution `DOC/STDS/GUIDES/DOC/WFLOW/CONTRACTS/TASK_CONTEXT_20260814_REGIONS_PRAGMA_PROJECT.yaml` : ABSENT.
64. DOC/STDS/GUIDES/GUIDE_TEST_HEADLESS_CODESYS_v1.0.md:187 → `DOC/STDS/GUIDES/GUIDE_GATES_ET_TESTS_v1.2.md` ; résolution `DOC/STDS/GUIDES/DOC/STDS/GUIDES/GUIDE_GATES_ET_TESTS_v1.2.md` : ABSENT ; cible présente depuis la racine du dépôt.
65. DOC/STDS/GUIDES/GUIDE_TEST_HEADLESS_CODESYS_v1.0.md:188 → `TOOLS/PLC_CSV_SNAPSHOT/codesys_console/T423_IHM/` ; résolution `DOC/STDS/GUIDES/TOOLS/PLC_CSV_SNAPSHOT/codesys_console/T423_IHM/` : ABSENT ; cible présente depuis la racine du dépôt.
66. DOC/STDS/GUIDES/GUIDE_TEST_HEADLESS_CODESYS_v1.0.md:189 → `AGENTS.md` ; résolution `DOC/STDS/GUIDES/AGENTS.md` : ABSENT ; cible présente depuis la racine du dépôt.
67. DOC/STDS/NAMING_CONVENTION.md:401 → `AUDITS/REX_Nommage_v1.0.md` ; résolution `DOC/STDS/AUDITS/REX_Nommage_v1.0.md` : ABSENT.
68. DOC/STDS/NAMING_CONVENTION.md:532 → `AUDITS/REX_Nommage_v1.0.md` ; résolution `DOC/STDS/AUDITS/REX_Nommage_v1.0.md` : ABSENT.
69. DOC/STDS/NAMING_CONVENTION.md:655 → `AUDITS/REX_Nommage_v1.0.md` ; résolution `DOC/STDS/AUDITS/REX_Nommage_v1.0.md` : ABSENT.

## Annexe B — empreintes des sources Markdown relues

SHA-256 des octets lors de la relecture finale (2026-12-05T21:37:58.990Z). Six AF ont été modifiées par une autre activité pendant cette session ; leurs contenus courants ont été relus. Les constats prioritaires cités restent présents.

- DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md — 12fc4121b1a529b24fbcbbbc07831fc3f9941f714be90e8c20631831bbe64090
- DOC/AF/AF_Partie-01_Analyse_Fonctionnelle_v2.1.md — 093c24fa783a9ef712949c2fc86ec66cc2de86b48a5ae44db5a5c61816d87c98
- DOC/AF/AF_Partie-02_Architecture_Programme/AF_Fiche_PRG_02_Acquisition_v1.0.md — f50918bb1ba461ed18591a8444c8777adcf67b7191b675d59ddf02028511cf9d
- DOC/AF/AF_Partie-02_Architecture_Programme/AF_Fiche_PRG_03_Modes_Cycle_v1.0.md — aa5711d7d55f52962c8a67b47f4fc38afd811b9ab2747751880e27e7d5e907a1
- DOC/AF/AF_Partie-02_Architecture_Programme/AF_Fiche_PRG_04_Treuils_Benne_v1.0.md — 8d90b0fafbcec8f20569d8c5ce177f362b77c5e0f685d74a149e9a656d963c70
- DOC/AF/AF_Partie-02_Architecture_Programme/AF_Fiche_PRG_05_Translation_v1.0.md — d9e204c36979d891596e74b69c0d3afa044cbf436418d87eac71d667f30c6405
- DOC/AF/AF_Partie-02_Architecture_Programme/AF_Fiche_PRG_06_Outputs_v1.0.md — d13b2da471b50de7560c9bdccea57c0b919deec1e666f77bb43bc6caf4db20dd
- DOC/AF/AF_Partie-02_Architecture_Programme/AF_Fiche_PRG_07_Supervision_v1.0.md — a86b4f61df363b13eef232322251cdf4c8b8a7fefedcf3f156f9385b908047e8
- DOC/AF/AF_Partie-02_Architecture_Programme_v3.2.md — c5b2e5f58c897a0fe07e7a2df721900231a5b59ff3eadb4f91307d066ccea229
- DOC/AF/AF_Partie-03_Contrats_Composants/FB_CycleTime_v1.0.md — d83c67d986465c7534b28450cb23d63e882d4a49de575bb8ca4ac59e7c456c62
- DOC/AF/AF_Partie-03_Contrats_Composants/FB_FaultCore_v1.0.md — bb625b3e2650d3718da4aa154a4a29214cb9c08008209b00cc4a2545ea979573
- DOC/AF/AF_Partie-03_Contrats_Composants_v2.3.md — 4eeca36bcdd58383de247d052a9f77369e987620ccd8d176d3f59ccae53c921a
- DOC/AF/AF_Partie-04_Mode_SemiAuto_Sequenceur_v2.3.md — 6e2471b7acea7e291ce0423d19e30905b0fba44ddf85bea2d2c0168b939fe13a
- DOC/AF/AF_Partie-05_Modes_Maintenance_v2.1.md — a76bc8226acad60b64dce3e1bccf08ae8a5d3a0facb2cf033976127aaae5434d
- DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md — d412ff2d549015c2ac08ca164c289be6273545ccee095afd8a2a229081d46e9c
- DOC/AF/AF_Partie-06_Fonction_Acquisition_Qualification_IO/FB_Acquisition_Preflight_v1.3.md — 475b182e3dbfd15aa88df93ebe092997f50a72f0170fe645862cf336c85fed25
- DOC/AF/AF_Partie-07_Interface_IHM_v2.3.md — aa23abb96363e4872f8116190492225e22671f1ad00d8ede19cfb86f196107c1
- DOC/AF/AF_Partie-08_Fonction_Joystick/FB_AxisScale_v1.0.md — 413909487d1d55d8ea58041d68870dd34a516ddfaebf2559e7edf34175ba0262
- DOC/AF/AF_Partie-08_Fonction_Joystick/FB_Joystick_v1.0.md — 78d636cd6eb9bdfb9bd9c704f0b9bdc8666b8a573ef63a852a85d3e7732d9b55
- DOC/AF/AF_Partie-08_Fonction_Joystick_v2.5.md — 4dedecdfb37248649dc30d5f58ce251d0cd851854aa3ac60266e636a03b8dc57
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_EncoderReliability_v1.0.md — 779e350acb88f2f54f3242cafd3b645da36161e9113d33f7fdef3b001cc6d27f
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Abs_v1.1.md — 8d016966f15fdbeea1ebab53ef7129713919a8c535ce49b238b80c3f374bfd83
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Homing_v1.1.md — ba7f24c57539d160af6a8b52eb74e5f1a11c4f8d0ef38acdf066ed8cd87f7876
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Homing_v1.2.md — 495060c1ed9a30614d12c343b8fc673db6af95dcb2b1563139bbe34ae9643b8f
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Safety_v1.1.md — c40071843dd5958e844475008cda8eadecc90c3a72a0f52eb94acfe01afa73d1
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_Scale_v1.1.md — 58ea204b8947eff2eb2e6f50d3ac83c5b32d666871cfe8dbbdefa6fd924389a9
- DOC/AF/AF_Partie-09_Fonction_Encoder/FB_Encoder_SpeedMeasure_v1.1.md — 92ddf50707cb49edf637d365f823bf9710a93103dea9497466265eab9bea14c9
- DOC/AF/AF_Partie-09_Fonction_Encoder_v2.4.md — 19945e2f4ed8c75836503c66e27aa958a3f40cd823054d72adba4a5291333c4f
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_Bucket_v1.0.md — 843d04fb40e15b7f6e5d821fce0abfe4d5ac2f3ad1efca54c3f3986057feb873
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_DriftGuard_v1.0.md — eefbf68c630c87788645fb50952cf7954a62ae04d09e0d7a2cb0f4dcb8e427eb
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_Safety_Winch_v1.0.md — 4a291d3d0d7ad5c9455e136df3d74ee727e947ad09f3bea37ec4251145b588f5
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_SpeedStep_v1.0.md — 9b409b984f6661f17d21d384c6b07d810954a78572471e3b039fc76eba164b58
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_SyncContactor_v1.0.md — fab0c70575bc5b172e9f0897581aefb7ecb1d635fa220240e1e19097129f9ebe
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_WinchLoadEstimator_v1.0.md — 992c153058e8e978fce3920bd1400a83cc57140891b02db79e6b6cde9673110e
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_WinchOutputInterlock_v1.0.md — 85839cecd8c6982f646ae56554ba2749d6129e205b70b13bc1bf15fd18cad05d
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_WinchStepShaper_v1.0.md — 1753d170f9641a20a0852db84b933fb028bde7d9077d1889a601dbde1755fed1
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_WinchSync_v1.1.md — dbf4573ae2585dab566e54c367d2ec3c13dbe97846239dfd4ae2bef271974288
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_Winch_Symmetry_v1.1.md — a93578da8ca53850a3d769a055115335381c277bcc5d7eb7c7e853a35c263b2a
- DOC/AF/AF_Partie-10_Fonction_Winch/FB_Winch_v2.0.md — 094b3f7ac779fee3dd695a1c652f775d7db33dbdfb86b7997c5a7d016b248fe7
- DOC/AF/AF_Partie-10_Fonction_Winch_v2.1.md — 77ccfadd4bc4448116a17cef1397164d79951372d7bad5b03f11417c63ee160e
- DOC/AF/AF_Partie-11_Fonction_Translation/FB_Safety_Translation_v1.1.md — 408d35b3ab007a9ac5499cb5b2b43f671c7f4e6a188ac78618e7cb26ea59d198
- DOC/AF/AF_Partie-11_Fonction_Translation/FB_TranslationOutputInterlock_v1.1.md — 491fa4e6468205204db132a92529b397183689549a9dcbfaa2c170c0bad66432
- DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_PositionDecoder_v1.1.md — 985a3edd6013b89914f166f713ac8608e96ce767f05d53866246f4a6b9057b94
- DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_PositionEstimator_v1.0.md — 60bfe09643a99fd85ab69c73de897f9ecc21d173eeecaec13a50a6d7a685bf72
- DOC/AF/AF_Partie-11_Fonction_Translation/FB_Translation_v1.1.md — 8130897179dabea31c0b562c1c9e4157d7811a109d3f651dbc78014d008d8fba
- DOC/AF/AF_Partie-11_Fonction_Translation_v2.4.md — 9c5c51f53500a294868eb42b7df2b08b5c740323fbaa14a1da6c3ef6285aff51
- DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_CanOpen_v1.0.md — 2f7c24f252ed15e6e4ddbbe06e331d054392d3b61c979e9d9c00d4e3cfcb8476
- DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_Ethercat_v1.1.md — a9fd0d3ccf93e125008ce765476a4f607695f74b5b9f59a31a784189e9c5d9e1
- DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_IhmHeartbeat_v1.1.md — f7598a299e9a7066fdb819c3f808b72ec444fe0c2a25fa9a2f6cd99329122d42
- DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.4.md — 9061dbc02967c00d3a16fddd9360a2fcd0d5f3dd80ea4b272f0c1df9f461118f
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_SimBench_v1.0.md — eb49169a5f1741341eddcd54f00f70a64b9087fce82b24bbd36c3d00a99d73ad
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Encoder_v1.1.md — 529a29390c4edac2aea513b6d54891dc9174bd0eb012b25287b8ba70bf403a59
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.0.md — 21ff6f3a6d0a931d1c10814cea3e39533713491aeb2275c35e8904e71c610518
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.1.md — 0664ba2ed396ede05c7061b0a79644b03c744c7c3fc8d2eb836daf57fbc8c4bb
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Safety_v1.0.md — 0a23152dfbab3a86fdf6d54dc27a8215a127d8c68675b67f09ceb5addf221d60
- DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Translation_v1.0.md — c7b3d553793b429e4076707d8c9a0b4f9e4abcd6226f96681be941f62776b663
- DOC/AF/AF_Partie-13_Fonction_Simulation_v2.5.md — 2f180839a136082f0c117ba1d40a52d766f7866b94bdbfc665b9c62898af991b
- DOC/AF/AF_Partie-14_Fonction_Troubleshooting/FB_TroubleshootingView_v1.2.md — 97e2c148f0a4e1df7e512493852d12e6d8e3b024605eb1bafeebab2981cc7b90
- DOC/AF/AF_Partie-14_Fonction_Troubleshooting/TROUBLESHOOTING_Translation_M3_v1.0.md — bc328e70c83fd102e602bdd51c3c314b14121ee188e1aa7dae86ed07d7ac1ce6
- DOC/AF/AF_Partie-14_Fonction_Troubleshooting_v1.4.md — c4657bed31b152feb1374e626da153b61288292155a5a4bc8bc53df0664c2254
- DOC/STDS/AUDIT_STRUCTS_MAPPING_20260827.md — 3e7d17bc416dc65556dd5c96446b997fc4369df7fa934c5f759a318a1fded4fa
- DOC/STDS/CODE_QUALITY_STANDARDS.md — fa2eae0849548254b4d9a3e99351c3c6dbe533eabfc1579087180e1a972ab853
- DOC/STDS/GUIDES/GUIDE_CONFIGURATION_IDE_CODESYS_v1.0.md — 108d8dd8ae6e381d5d32afe5ce69f3fcd997c863caa27b6548f57590b8158748
- DOC/STDS/GUIDES/GUIDE_EDITION_AF_v1.0.md — 61fead18df98c40a2cb4eb0793a8489e33ee902251805e771363820ee57797f8
- DOC/STDS/GUIDES/GUIDE_GATES_ET_TESTS_v1.2.md — 5d60a914fd54b41f3c5275dd903404f47e5de7640c6c50d83a60fb96181fabe7
- DOC/STDS/GUIDES/GUIDE_IMPLEMENTATION_LADDER_PLCOPEN_XML_v1.0.md — d71fc0307969ef1ce9690e14296fd3b797b0bea451a7962c5ec088c722be97de
- DOC/STDS/GUIDES/GUIDE_IMPLEMENTATION_ST_PLCOPEN_XML_v1.0.md — ace9e33fc79060450ed3bd08d3b8f4a2be646984b1034791f31a28d4500418a5
- DOC/STDS/GUIDES/GUIDE_METHODOLOGIE_AF_ET_TESTS_2_ETAGES_v1.0.md — 38bd5c905ac6100653e38d16d9073975706e00376992b952796cd979e47aadc0
- DOC/STDS/GUIDES/GUIDE_SEQUENCEUR_v1.2.md — 1e9a795400d922b44329e0a628357137324df39d8b37e825d83fcd1f64ed7567
- DOC/STDS/GUIDES/GUIDE_TEST_HEADLESS_CODESYS_v1.0.md — 74473641329f06ad97cf29f59efe1fb2f7ff63234be38f749fdd70f481c071b7
- DOC/STDS/GUIDES/GUIDE_VISUALISATION_CODESYS_v1.0.md — 4d6d96afd0873192b0de0206d7893b44e00b9e0a640625b5ab26d8106b939140
- DOC/STDS/GUIDES/tc6_xml_v201_technical_doc.md — 23e5de23347e4b4393d38e876afbcdd1ed898f0785cf2aef68f1610a31bf3fa1
- DOC/STDS/NAMING_CONVENTION.md — 07301094dc3da4a34d62537b1f035ebb0b65f86dcdf24a054ce2e0c13a995151
- DOC/STDS/TWINBENCH_SIGNAL_CONVENTION_v1.0.md — 2fb1a649ea7e30386c8c6696afadeaa59892716d250c93dfc942d466ae51e431

## Critères et limites

- AC2 : rapport présent, versions, liens, renvois absents et contradictions cités avec fichier:ligne. Vérification finale mécanique jointe dans l’inventaire ; validation de fond réservée à l’exploitant/reviewer.
- AC1/AC3 : voir l’inventaire et ses sorties brutes ; git status fonctionne, git ls-files reste refusé. Le checkout évolue concurremment ; AC3 ne reçoit pas de PASS global.
- Pas de demande d’export CODESYS : M1 ne nécessite aucune lecture de Device.export.
- Aucun correctif ni garde automatique créé : seul l’audit demandé est autorisé, avec exactement deux livrables ; les corrections éventuelles relèvent d’un futur lot approuvé.
