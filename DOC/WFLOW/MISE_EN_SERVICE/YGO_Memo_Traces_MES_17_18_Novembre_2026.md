# Mémo des traces de mise en service YGO

**Séance des 17–18 novembre 2026 · Premier inventaire établi le 3 décembre 2026.**

## Périmètre et lecture

14 enregistrements ont été lus dans leurs données XML, ainsi que 6 fichiers de configuration associés. Le périmètre couvre les fichiers datés des 17 et 18 novembre présents dans le dossier des traces du dépôt. Les numéros 98, 100 et 108 désignent chacun plusieurs fichiers distincts. Chaque fiche conserve le lien et le nom du fichier source.

Les périodes indiquées utilisent les timestamps du fichier en secondes, arrondis au centième. Elles constituent des repères locaux à chaque trace. Elles ne donnent pas l’heure de la journée et ne prouvent pas la synchronisation entre deux fichiers.

Le tri s’appuie sur les signaux et transitions enregistrés. Le mode est déclaré confirmé lorsqu’un canal de mode existe. Un déroulement d’étapes et des demandes cycle permettent de repérer une séquence automatique probable. Une étape interne fixe peut rester mémorisée en manuel. Les libellés des étapes suivent E_AutoCycleStep du dépôt, à recouper si la version chargée diffère.

La provenance terrain vient du classement dans la séance et des documents MES. Les fichiers ne contiennent pas de canal SimulationModeActive permettant de la vérifier seuls. La version PLC et les bypass sont souvent absents. Aucune cause racine n’est attribuée dans cet inventaire.

Les plages M3 en mouvement sont repérées par la fréquence enregistrée au-dessus de 0,5 Hz. Les positions et vitesses codeurs renseignent les treuils. Les rampes peuvent être étudiées qualitativement dans ces données, mais l’accélération mécanique n’a pas été calculée dans cette première passe.

## Où chercher selon le sujet

- **Manuel confirmé** — Suivi 98 Cycle, Suivi 107. Phases manuelles confirmées également dans les deux Suivi 100, Suivi 105 et Suivi 108 treuils.
- **Cycle et changements d’étapes** — les deux Suivi 100, Suivi 102, Suivi 103 et Suivi 108 M3.
- **Approches, fréquence et frein M3** — Suivi 98 Translation, Suivi 99, les deux Suivi 100, Suivi 102, Suivi 103 et Suivi 108 M3.
- **Commandes, freinage et synchronisme M1/M2** — Suivi 104 à 108 treuils. Suivi 107 apporte les vitesses métriques et une acquisition plus fine.
- **Arrêts et défauts à approfondir** — Suivi 101 vers 80–86 s, Suivi 102 vers 302–310 s, Suivi 107 vers 630–638 s et après 705 s, Suivi 108 treuils vers 373–400 s et 661–710 s.
- **Référencement / homing** — Suivi 107 contient les canaux nécessaires, mais son homing reste au repos dans la fenêtre enregistrée.

## Fiches des enregistrements

### 1. Suivi 98 · Cycle / treuils / M3 en manuel

**17 novembre · 49 canaux · 594 échantillons par canal · fenêtre 0,10–59,69 s · pas médian 100 ms.**

Mode MAINT_N1 enregistré pendant toute la trace. L’étape interne du cycle reste pourtant à 2. C’est un exemple où la valeur d’une étape seule ne permet pas de déduire le mode actif.

- **0,10–59,69 s** — Contexte manuel constant. Commande de fréquence M3 variable, joystick et position estimée M3 disponibles.
- **40,90–41,10 s** — Impulsion de commande de montée/fermeture M2. À rapprocher du geste Y et de l’ouverture benne.

À utiliser pour étudier le contexte manuel, les commandes M3 et une intervention M2. Le canal M3_SetpointFrequencyHz décrit une consigne, pas une vitesse mécanique mesurée.

Source — [Suivi_98_CycleSemiAuto_M3_MANU_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_98_CycleSemiAuto_M3_MANU_20261117.trace)

### 2. Suivi 98 · Translation M3, plusieurs déplacements

**17 novembre · 39 canaux · 667 échantillons par canal · fenêtre 0,10–66,99 s · pas médian 100 ms.**

Mode absent. Étape publiée à 0 et demande cycle inactive dans l’enregistrement. Pilotage hors cycle probable, sans preuve autonome du niveau manuel.

- **6,40–22,29 s** — Première séquence de fréquence M3, avec passage bref sous le seuil de 0,5 Hz autour de 18,55–18,65 s.
- **27,13–39,98 s et 50,33–56,64 s** — Deux autres séquences M3. Commandes, fréquence, capteurs, frein et joystick permettent de repérer approches et arrêts.

À utiliser pour les profils de fréquence et les transitions du frein. Le booléen Error du mouvement M3 reste faux.

Source — [Suivi_98_Translation_M3_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_98_Translation_M3_20261117.trace)

### 3. Suivi 99 · M3, quatre trajets et arrêts

**17 novembre · 39 canaux · 744 échantillons par canal · fenêtre 0,10–74,40 s · pas médian 100 ms.**

Mode absent. Étape publiée à 0. Le nom évoque le manuel et deux allers-retours, compatibles avec les quatre séquences enregistrées.

- **1,80–16,00 s puis 17,10–30,90 s** — Deux premiers trajets. Front Trémie vers 15,00 s et changement P1 vers 30,10 s.
- **32,80–47,20 s puis 55,30–69,10 s** — Deux trajets suivants. Front Trémie vers 46,20 s et changements P1 vers 68,10–68,30 s.

Bon candidat de comparaison pour les approches et arrêts M3. Error, SafeStop et demande PowerCutOff enregistrés restent faux. Cela ne documente pas tous les défauts de la machine.

Source — [Suivi_99_Translation_M3_MANU_2allerretour_OK_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_99_Translation_M3_MANU_2allerretour_OK_20261117.trace)

### 4. Suivi 100 · Arrivée trémie et changements de cycle

**17 novembre · 41 canaux · 990 échantillons par canal · fenêtre 0,09–98,99 s · pas médian 100 ms.**

Mode SEMI_AUTO mesuré jusqu’à 91,69 s, puis MAINT_N1.

- **3,49–18,29 s** — Fréquence M3 au-dessus de 0,5 Hz de 3,49 à 17,79 s. Front Trémie à 16,79 s, retour frein fermé à 18,29 s.
- **18,29–49,79 s** — Étapes publiées 15 puis 18, correspondant à l’arrivée trémie puis à la fin de passe selon l’énumération du projet.
- **49,79–91,69 s** — Alternance d’étapes 19 et 18, à examiner pour les reprises ou replis. Passage en manuel à 91,69 s.

À utiliser pour comparer arrivée capteur, décroissance de fréquence et fermeture du frein. Le motif des passages en étape 19 reste à établir.

Source — [Suivi_100_Translation_M3_AUTO_Step14_Tremie bug_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_100_Translation_M3_AUTO_Step14_Tremie%20bug_20261117.trace)

### 5. Suivi 100 · Phase semi-auto puis reprise manuelle

**17 novembre · 41 canaux · 1290 échantillons par canal · fenêtre 0,10–129,00 s · pas médian 100 ms.**

Modes directement enregistrés. MAINT_N1 jusqu’à 7,70 s, SEMI_AUTO de 7,70 à 92,10 s, puis MAINT_N1.

- **11,70–33,70 s** — Étapes 14 puis 15. Déplacement M3 de 16,30 à 30,60 s. Front Trémie à 29,60 s, retour frein fermé à 31,10 s.
- **33,70–92,10 s** — Étape 16, associée au vidage. Commande frein M2 présente dans la trace, à examiner avec les gestes opérateur.
- **94,60–106,80 s** — Nouveau déplacement M3 en MAINT_N1. L’étape interne reste à 16 tandis que l’étape publiée revient à 0.

Fichier particulièrement utile pour comparer deux modes dans un même enregistrement. Le nom « DepassBenneBug » est un commentaire de contexte, pas une mesure de dépassement.

Source — [Suivi_100_Translation_M3_AUTO_Step14_DepassBenneBug_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_100_Translation_M3_AUTO_Step14_DepassBenneBug_20261117.trace)

### 6. Suivi 101 · Quatre trajets M3 puis défaut

**17 novembre · 30 canaux · 994 échantillons par canal · fenêtre 0,09–99,39 s · pas médian 100 ms.**

Mode absent. Étape publiée à 0 et demande de démarrage cycle à 0 sur toute la trace. Le nom « MANU » reste à recouper.

- **5,09–36,99 s** — Deux trajets M3, séparés par un arrêt.
- **50,40–79,99 s** — Deux autres trajets. Dernier arrêt de fréquence autour de 80 s.
- **80,59–85,89 s** — SafeStop enregistré actif. Le booléen Error du mouvement passe à vrai à 81,60 s et reste vrai jusqu’à la fin.

À utiliser pour la chronologie arrêt / SafeStop / erreur mouvement. Mot d’état variateur, identifiant précis de défaut, mode et bypass ne sont pas enregistrés dans ce fichier.

Source — [Suivi_101_Translation_M3_MANU_P1cuttoff_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_101_Translation_M3_MANU_P1cuttoff_20261117.trace)

### 7. Suivi 102 · Vidage, retour P1, autres manœuvres puis défaut

**17 novembre · 39 canaux · 3204 échantillons par canal · fenêtre 0,10–320,40 s · pas médian 100 ms.**

Mode absent. Déroulement du cycle étayé par l’étape publiée, sa progression et les demandes M3. Après 90,20 s, le cycle publié reste au repos, sans preuve directe du mode.

- **0,10–65,10 s** — Étapes 14, 15, 16 puis 18. Arrivée Trémie avec changements de capteur à 24,10–24,30 s. Retour frein fermé dès 24,10 s. Commandes freins treuils disponibles pendant le vidage.
- **65,10–90,20 s** — Étape 2. Déplacement M3 de 65,50 à 71,40 s, puis attente avant retour de l’étape publiée à 0.
- **130,70–141,20 s** — Autre trajet M3 alors que l’étape publiée reste à 0.
- **301,90–320,40 s** — Brève manœuvre M3, puis SafeStop actif de 304,30 à 309,80 s. Error mouvement devient vrai vers 305,40 s.

À utiliser pour plusieurs sujets distincts selon la période. Le nom du fichier décrit surtout le début, alors que la fin contient une autre séquence et un défaut.

Source — [Suivi_102_Translation_M3_AUTO_TremiePastropPouss&e_OuvertureFreinglisse_OK_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_102_Translation_M3_AUTO_TremiePastropPouss%26e_OuvertureFreinglisse_OK_20261117.trace)

### 8. Suivi 103 · Trémie, vidage et retour P1

**17 novembre · 39 canaux · 933 échantillons par canal · fenêtre 0,09–93,29 s · pas médian 100 ms.**

Mode absent. L’enchaînement publié 14, 15, 16, 18, 2 et les demandes cycle étayent une séquence semi-automatique.

- **5,29–19,99 s** — Translation vers la trémie puis arrivée. Retour frein fermé vers 18,49 s et changement du capteur Trémie vers 18,69 s.
- **19,99–60,09 s** — Arrivée, ouverture/vidage puis fin de passe.
- **60,09–93,29 s** — Étape 2 avec trajet retour M3 de 60,49 à 74,39 s.

À utiliser pour un enchaînement sans Error mouvement, SafeStop ou PowerCutOff dans les canaux enregistrés. Le bypass PowerCutOff vient du nom et de la revue MES, pas d’un canal de cette trace.

Source — [Suivi_103_Translation_M3_AUTO_TrémiePousséAfondPasDefaut_ByPassCuttOFf__20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_103_Translation_M3_AUTO_Tr%C3%A9miePouss%C3%A9AfondPasDefaut_ByPassCuttOFf__20261117.trace)

### 9. Suivi 104 · Essais courts M1/M2 et benne

**18 novembre · 44 canaux · 426 échantillons par canal · fenêtre 0,09–42,59 s · pas médian 100 ms.**

Mode absent. Étape interne du cycle à 0. Le nom propose MAINT_N1 et bypass communication opérateur, sans canaux directs permettant de confirmer ces deux points.

- **0,09–7,79 s** — ErrorId sécurité M1 vaut 4096 puis retombe à 0. Sa cause n’est pas attribuée dans ce tri.
- **11,69–16,09 s** — Impulsions de commande M2 puis commande simultanée M1/M2.
- **26,09–31,29 s** — Autres impulsions M1/M2 puis M2 seul. Positions codeurs et ouverture benne disponibles. Consigne M3 nulle.

À utiliser pour comparer demandes, relais, retours contacteurs et variation de position. Les mouvements M1 sont de faible amplitude dans les positions enregistrées.

Source — [Suivi_104_M1M2_MaintN1_AvecBypassOperatorComm _20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_104_M1M2_MaintN1_AvecBypassOperatorComm%20_20261118.trace)

### 10. Suivi 105 · Débogage treuils, avec interruption de données

**18 novembre · 57 canaux · 618 échantillons par canal · fenêtre 0,09–344,85 s · pas médian 100 ms.**

Mode mesuré MAINT_N2, passage MAINT_N1 de 324,35 à 327,45 s, puis MAINT_N2. BypassOperatorComm M1/M2 vrai et JoystickOperational faux sur les données présentes.

- **0,09–34,49 s** — Premier bloc de mesures.
- **34,49–317,65 s** — Trou de données de 283,16 s. Aucun événement ne peut être reconstitué à l’intérieur.
- **330,85–340,95 s** — Courtes commandes M2 en montée puis descente, puis M1/M2 en montée et M1 seul. Positions et valeurs brutes de vitesse codeurs changent.

À utiliser pour le diagnostic commande / autorisations / frein. La continuité temporelle est rompue. Les contacteurs de vitesse enregistrés restent à 0 malgré certaines demandes relais.

Source — [Suivi_105_Treuils_M1M2_Debug_TracePasTop_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_105_Treuils_M1M2_Debug_TracePasTop_20261118.trace)

### 11. Suivi 106 · Commandes synchrones en MAINT_N2

**18 novembre · 57 canaux · 334 échantillons par canal · fenêtre 0,10–33,40 s · pas médian 100 ms.**

Mode MAINT_N2 directement mesuré. JoystickOperational vrai et BypassOperatorComm M1/M2 faux.

- **3,90–5,30 s** — Commandes de montée M1 et M2 simultanées.
- **9,60–10,20 s** — Commandes de descente M1 et M2 simultanées.
- **0,10–33,40 s** — Positions codeurs constantes et valeurs de vitesse codeurs nulles malgré ces commandes.

À utiliser pour comparer commandes émises et retours figés. Le nom évoque une perte EtherCAT, mais aucun état réseau dédié enregistré ne permet ici d’établir cette cause.

Source — [Suivi_106_Treuils_M1M2_PerteEthercat_N2MvtSyncok_BugBenneAuto_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_106_Treuils_M1M2_PerteEthercat_N2MvtSyncok_BugBenneAuto_20261118.trace)

### 12. Suivi 107 · Treuils au joystick, acquisition à 10 ms

**18 novembre · 59 canaux · 10000 échantillons par canal · fenêtre 618,21–718,77 s · pas médian 10 ms.**

Mode MAINT_N1 mesuré. Malgré le nom « GraphHoming », la séquence homing reste à 0, Active faux et Homed vrai pendant toute la fenêtre.

- **618,21–630,76 s** — Manœuvres M1/M2, positions et vitesses codeurs disponibles.
- **630,06–638,39 s** — Impulsion PowerCutOffRequest vers 630,06–630,11 s. Boucle AU enregistrée ouverte vers 630,08–638,29 s et SafeStop treuils actif.
- **640,66–667,66 s** — Manœuvres M2 seul puis commandes M1/M2 communes vers 656,99–665,56 s, suivies de variations de vitesse.
- **699,37–718,77 s** — Autres commandes treuils. SafeStop M1/M2 devient actif vers 705,01 s et reste actif jusqu’à la fin.

À utiliser pour l’inertie, les retours frein, le synchronisme et les événements rapides. Les temps commencent à 618 s dans le fichier, pas à zéro. Cette fenêtre ne montre aucun déroulement du homing.

Source — [Suivi_107_M1M2_Winch_Joy_Cod_GraphHoming_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_107_M1M2_Winch_Joy_Cod_GraphHoming_20261118.trace)

### 13. Suivi 108 · Longue séquence treuils, semi-auto puis manuel

**18 novembre · 57 canaux · 7873 échantillons par canal · fenêtre 0,10–788,24 s · pas médian 100 ms.**

Mode mesuré SEMI_AUTO jusqu’à 652,68 s, puis MAINT_N1. Bref retour SEMI_AUTO de 736,88 à 737,68 s. BypassOperatorComm M1/M2 faux.

- **0,10–373,30 s** — Séquences répétées de commandes M2 seul et M1/M2 synchrones. Positions, vitesse codeurs, paliers et freins sont enregistrés.
- **373,30–400,35 s** — SafeStop M1 et M2 actif, puis reprise de commandes.
- **400,35–652,68 s** — Autres séquences treuils en semi-auto, puis passage en manuel.
- **661,48–710,38 s** — Plusieurs activations ErrorMecaE sur M1/M2. ErrorMecaB M2 actif de 695,58 à 700,38 s.
- **712,08–788,24 s** — Reprise de commandes de montée puis changements brefs de mode en fin d’enregistrement.

À utiliser pour les paliers, le synchronisme, le freinage et les défauts treuils. Les étapes du GRAFCET ne sont pas enregistrées dans cette trace.

Source — [Suivi_108_M1M2_Winch_Joy_Cod_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_108_M1M2_Winch_Joy_Cod_20261118.trace)

### 14. Suivi 108 · M3 et GRAFCET, fin de séance

**18 novembre · 39 canaux · 8151 échantillons par canal · fenêtre 0,09–816,12 s · pas médian 100 ms.**

Mode absent. Nombreux enchaînements cohérents d’étapes publiées et de demandes cycle, étayant des séquences semi-automatiques.

- **0,09–60,88 s** — Fin d’extraction, montée, égouttage, translation Trémie et vidage. Étapes 11, 12, 13, 14, 15, 16, 18.
- **60,88–555,60 s** — Retours P1, phases de plongée et remontée, puis quatre autres arrivées/vidages. Arrivées trémie observées vers 178,53, 288,70, 429,71 et 541,28 s.
- **555,60–605,37 s** — Dernier retour P1 puis nouvelle plongée. Étape 6 maintenue environ 590,37–605,37 s.
- **605,37–641,37 s** — Étape 19, puis repos, puis étape 1.
- **641,37–816,12 s** — Étape publiée au repos. Fréquence M3 au-dessous du seuil de mouvement retenu.

À utiliser pour plusieurs séquences du cycle et dix trajets M3, avec profils de fréquence et retours frein. Error mouvement, SafeStop et PowerCutOff M3 restent faux. Le motif de l’étape 19 et les bypass actifs restent à recouper.

Source — [Suivi_108_M3_Tranlation_FinMES_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/Suivi_108_M3_Tranlation_FinMES_20261118.trace)

## Configurations associées

Ces six fichiers définissent des listes de variables. Leur XML ne contient aucune série TraceData/TraceVariable. Ils servent à préparer de futures acquisitions.

- [CycleSemiAuto_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/config/CycleSemiAuto_20261117.trace) — 48 variables configurées.
- [M3_Translation_20261117.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/config/M3_Translation_20261117.trace) — 30 variables configurées.
- [Trace_EtherCAT_Coupure_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/config/Trace_EtherCAT_Coupure_20261118.trace) — 35 variables configurées.
- [Trace_M1M2_Winch_Joy_Cod_GraphHoming_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/config/Trace_M1M2_Winch_Joy_Cod_GraphHoming_20261118.trace) — 59 variables configurées.
- [Trace_Treuils_M1M2_Debug_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/config/Trace_Treuils_M1M2_Debug_20261118.trace) — 57 variables configurées.
- [Trace_Treuils_M1M2_Descente_20261118.trace](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/TOOLS/PLC_CSV_SNAPSHOT/RESULTS/trace/config/Trace_Treuils_M1M2_Descente_20261118.trace) — 27 variables configurées.

## Qualité et précautions de comparaison

**Suivi 105 contient une interruption de 283,16 s**, entre 34,49 et 317,65 s. Les fiches ne prolongent aucun état à l’intérieur de ce trou.

**Suivi 107 utilise un pas médian de 10 ms. Les autres enregistrements sont autour de 100 ms.** Un front très bref peut manquer ou son ordre précis rester indéterminé à 100 ms. Les temps indiqués décrivent le premier échantillon observé.

**Étape interne et étape publiée peuvent diverger.** Suivi 98 Cycle affiche MAINT_N1 tout en gardant CycleStep à 2. Suivi 100 Dépassement conserve l’étape interne 16 après le retour de l’étape publiée à 0 et du mode à MAINT_N1. Ces cas justifient le recoupement des signaux demandé.

**Suivi 106 montre des commandes avec des mesures codeurs figées.** Cela permet de sélectionner un extrait pour investigation. La perte EtherCAT évoquée par le nom du fichier reste une attribution à recouper.

**Les libellés « OK », « Bug », « bypass » et « MANU » des noms restent des indications de contexte.** Le texte des fiches précise les confirmations obtenues dans les données. Une absence du booléen Error M3 ne vaut pas absence de tout défaut machine.

## Traçabilité de ce tri

Contrôles effectués sur les 14 XML — égalité du nombre de valeurs et timestamps pour chaque canal, limites temporelles, pas médian, trous d’acquisition, changements de mode et d’étape, plages de fréquence et changements des signaux de défaut. Cette passe fournit des extraits à approfondir. Les gestes opérateur exacts, les causes des défauts et les versions chargées restent à reconstituer lors des recherches ciblées.

Sources de nomenclature — [Modes](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/CODE/F_MODES/E_Mode.st) · [Étapes du semi-auto](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/main/CODE/G_CYCLE/_TYPES/E_AutoCycleStep.st).

Empreintes Git des fichiers utilisés, pour retrouver exactement les sources de cet inventaire.

- Suivi_100_Translation_M3_AUTO_Step14_DepassBenneBug_20261117.trace — blob Git 612b9bf6788f34a823aab2d692952a3a02c0d68d.
- Suivi_100_Translation_M3_AUTO_Step14_Tremie bug_20261117.trace — blob Git 645153dfea613a5193e6628ef0a9b29d1b61f4e0.
- Suivi_101_Translation_M3_MANU_P1cuttoff_20261117.trace — blob Git 83b49f475770b3d98eb156ed5e2785403846f89f.
- Suivi_102_Translation_M3_AUTO_TremiePastropPouss&e_OuvertureFreinglisse_OK_20261117.trace — blob Git e862728979234f3154a8ccdddce67fb2d129ef74.
- Suivi_103_Translation_M3_AUTO_TrémiePousséAfondPasDefaut_ByPassCuttOFf__20261117.trace — blob Git 60b6887a5f040c048943efa1031afdd443386240.
- Suivi_104_M1M2_MaintN1_AvecBypassOperatorComm _20261118.trace — blob Git 10d4f389a6b1e2b4c4e3808aa69f76d58bf27d8f.
- Suivi_105_Treuils_M1M2_Debug_TracePasTop_20261118.trace — blob Git f7c68afb874914d14c61dd76195085bc6dd6ad36.
- Suivi_106_Treuils_M1M2_PerteEthercat_N2MvtSyncok_BugBenneAuto_20261118.trace — blob Git 5561800423861f4b6ffb75edad6e26b7ce8068ef.
- Suivi_107_M1M2_Winch_Joy_Cod_GraphHoming_20261118.trace — blob Git d06c7a7f181d27bbbdb2b48709c79829f3ded1e9.
- Suivi_108_M1M2_Winch_Joy_Cod_20261118.trace — blob Git ff9946923b9217f0af7e8e5c9516a3c37ca5e23c.
- Suivi_108_M3_Tranlation_FinMES_20261118.trace — blob Git ab477e583755282d85a0ee66b6cab7fd1931f549.
- Suivi_98_CycleSemiAuto_M3_MANU_20261117.trace — blob Git a3e8899b8f9cd88aa862a8e5939fc6db40cb1195.
- Suivi_98_Translation_M3_20261117.trace — blob Git c6b9612b6d319d0a2391b5b4211ed42749353761.
- Suivi_99_Translation_M3_MANU_2allerretour_OK_20261117.trace — blob Git fcbe072652da0560adf12985a499f723f8675c74.