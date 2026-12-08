# T427-N5_MATRICE_ECARTS_v1.0.md

**Décompte des écarts vérifiés — A : 3 · B : 1 · C : 1 · S : 8 · Total : 13**

## Écarts S à soumettre à l’exploitant

- **N5-01** · AF-01 · Portée du bypass d’auto-test sur la coupure métier AU.
- **N5-02** · AF-03 · Acquittement local AU conditionné par `Enable`.
- **N5-03** · AF-09 · Preset Homing centre-plage non implémenté.
- **N5-04** · AF-10 · Effacement de mémoires de défaut treuil par le bypass global sans front `Reset`.
- **N5-05** · AF-11 · Butées M3 : cause 6 temporisée à 1,5 s, avec `SafeStop` et `PowerCutOff` associés à la même cause.
- **N5-06** · AF-11 · Permis M3 consommés par la commande et condition procédé supplémentaire vers Trémie.
- **N5-07** · AF-11, AF-05, AF-07, AF-14 · Desserrage direct du frein M3 en maintenance N2 en aval de la barrière finale.
- **N5-09** · AF-06, AF-04, AF-10 · Incohérence codeur sans perte bus absente des entrées Modes et Safety treuil examinées.

**ADVISORY — M1 partiel.** Les constats ci-dessous sont établis par lecture statique. La couverture exhaustive des 14 parties reste à compléter. Durée de la revue : 126 s. Horodatage de fin des vérifications : 2026-12-08 14:25:08 CET.

## Référence et contrôle de portée

Le code est lu dans `3ab2e9581b6afacc9960ecfd77cd5313a0dda405`, programme `v0.7.49_MES_FinDeJournee_20261118`, confirmé en service par l’exploitant. Les ancres AF désignent les fichiers de travail du 8 décembre. Plusieurs AF ont évolué depuis le commit PLC, ce qui explique le recours à deux références distinctes.

Documents lus ou consultés, heures locales CET :

- **14:23:02** · `TOOLS/AGENT_WORKFLOW/prompts/subagent_preamble.md`, `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/CONTRACTS/TASK_CONTRACT_T427-N5.yaml` et constats prioritaires de `DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427-N2_REVUE_AF_STDS_20261205_v0.1.md`. `AGENTS.md` a été fourni dans la mission et `DOC/WFLOW/TASKS_ACTIVE_SUMMARY.md` a été lu par le hook au démarrage, sans heure distincte communiquée.
- **14:23–14:25** · Passages des AF et sous-fiches ancrés ci-dessous, `DOC/STDS/CODE_QUALITY_STANDARDS.md`, `DOC/STDS/NAMING_CONVENTION.md` et `TOOLS/AGENT_WORKFLOW/docs/AGENT_OUTPUT_STANDARD.md`.

1. **AC1 [PARTIEL]** · Chaque ligne retenue porte une ancre AF et une ancre ST. La revue par exigence et le sondage indépendant de dix écarts restent à faire.
2. **AC2 [DÉCOMPTE VÉRIFIÉ SUR LA MATRICE]** · Les 13 lignes ont chacune une catégorie. Les huit lignes S sont toutes reprises en tête pour arbitrage.
3. **Lecture seule [VÉRIFIÉE POUR LES ACTIONS DE LA MISSION]** · `git rev-parse --verify '3ab2e958^{commit}'` a renvoyé le SHA indiqué. `git diff --name-only 3ab2e958 -- CODE/ DOC/AF/` a listé exclusivement des AF. Aucun fichier n’a été écrit pendant la mission et `Device.export` n’a pas été consulté. Le checkout partagé présentait des changements concurrents. Sortie brute du dernier `git --no-optional-locks status --short` :

   ```text
    M .vscode/sessions.json
   D  TOOLS/LM_STUDIO/README.md
   D  TOOLS/LM_STUDIO/stream_lmstudio.py
    M TOOLS/README.md
   ?? DOC/WFLOW/TASKS/T427_WORKFLOW_AGENTS/T427-N4_RAPPORT_AUDIT_v1.0.md
   ```

## Matrice des écarts

### Parties prioritaires AF-01, AF-03, AF-09, AF-10 et AF-11

- **N5-01 · AF-01 · S · F01.07** · `DOC/AF/AF_Partie-01_Analyse_Fonctionnelle/FB_Safety_EmergencyManagement_v1.4.md:402–404` · `CODE/B_AU_SECURITE/FB_Safety_EmergencyManagement.st:210–235` et `:525–531` · **Constat.** La fiche indique qu’en séquence `BypassRedundancyTest` peut faire ignorer `PowerCutOffRequest`. Dans le code, la demande effective est conditionnée par `BypassPowerCutOff` et `BypassArmingPreconditions`. `BypassRedundancyTest` agit sur les tests A/B, et la demande effective atteint l’avortement de la séquence et la chute du maintien. **Proposition.** Faire arbitrer la portée attendue des bypass MES et vérifier leurs valeurs en service avant de corriger la fiche.

- **N5-02 · AF-03 · S · TC-P03-002** · `DOC/AF/AF_Partie-03_Contrats_Composants_v2.3.md:62–64` et `:252–255` · `CODE/B_AU_SECURITE/FB_Safety_EmergencyManagement.st:128–132`, `:139–157` et `:189–207` · **Constat.** Le front `Reset` est détecté à chaque appel, puis l’acquittement local est exécuté sous `IF Enable`. La branche de neutralisation remet elle-même à zéro certains états Cause/Ack. Cela diverge de l’exigence d’acquittement indépendant d’un état externe. Le constat porte sur les mémoires locales de l’AU. **Proposition.** Faire arbitrer séparément la conservation des mémoires locales, l’acquittement et le réarmement matériel. Vérifier les transitions `Enable` et `Reset` sur banc avant toute évolution.

- **N5-03 · AF-09 · S · F09.08 / TC-P09-070** · `DOC/AF/AF_Partie-09_Fonction_Encoder_v2.4.md:148–153` et `:273–277` · `CODE/E_CODEURS/FB_Encoder_Homing.st:231–248` et `:257–279` · **Constat.** Les branches de choix de la cible convergent vers `PresetValue := RawPos`. Le preset centre-plage et sa validation spécifique sont **non implémentés au commit 3ab2e958**. Ce contrôle confirme sur le programme en service la divergence déjà annoncée dans le chapô à la ligne 49 et donne une suite au constat C04 de N2. **Proposition.** Conserver F09.08 et TC-P09-070. Arbitrer leur traitement avec l’exploitant à partir de la qualification du codeur et de la transaction preset sur banc.

- **N5-04 · AF-10 · S · TC-P10-037.1** · `DOC/AF/AF_Partie-10_Fonction_Winch/FB_Safety_Winch_v1.0.md:188–194` et `:302–306` · `CODE/H_TREUILS_BENNE/FB_Safety_Winch.st:185–203`, `:488–508` et `:549–566` · **Constat.** Le scénario demande un front `Reset` au retour d’`Enable`. La fiche décrit aussi `BypassGlobal` comme forçant `ErrorId` à zéro. Le code efface, sous ce bypass seul, les mémoires locales de plusieurs défauts, dont survitesse et dérive, et purge les causes vives. L’effet porte donc aussi sur les mémoires internes qui alimentent l’arbitrage. Cette lecture ne démontre aucun redémarrage physique. **Proposition.** Faire arbitrer la portée de l’exception de maintenance. Vérifier sur banc le retour du bypass et la nécessité d’une commande consciente après disparition des causes.

- **N5-05 · AF-11 · S · F11.02** · `DOC/AF/AF_Partie-11_Fonction_Translation_v2.4.md:348–351` et `DOC/AF/AF_Partie-11_Fonction_Translation/FB_Safety_Translation_v1.1.md:189`, `:215–216` · `CODE/I_TRANSLATION/FB_Safety_Translation.st:196–209` et `:264–269` · **Constat.** Le code qualifie la cause 6 par la combinaison butée, demande dans le sens concerné et état du variateur, maintenue 1,5 s. Cette cause est déclarée non mémorisée dans le socle. À son activation, elle contribue au défaut pilotant `SafeStop` et entre dans le masque `PowerCutOff`. Pour cette cause, cela diverge à la fois de l’instantanéité de la fiche et de l’escalade à 2,5 s puis 5 s mémorisée du chapô. Le constat C01 de N2 doit distinguer cette cause de l’interdiction directionnelle initiale et des autres surveillances de mouvement. **Proposition.** Soumettre les trois comportements documentés ou observés à l’exploitant et demander un arbitrage sur les déclencheurs, les délais et la mémorisation.

- **N5-06 · AF-11 · S · F11.02** · `DOC/AF/AF_Partie-11_Fonction_Translation/FB_Safety_Translation_v1.1.md:165–175` et `DOC/AF/AF_Partie-11_Fonction_Translation_v2.4.md:331–342` · `CODE/I_TRANSLATION/FB_Safety_Translation.st:280–291` et `CODE/M_MAIN/PRG_05_Translation.st:561–567`, `:616–617`, `:710–711` · **Constat.** Le bloc Safety publie les faits `TremieLimitClear` et `MaintenanceLimitClear`. `PRG_05` calcule les permis effectifs et les transmet au pilotage et à la requête d’interlock final. Le permis Trémie comporte en plus `NOT M3_TremieProcessBlock`, condition omise de la formule du chapô. Le constat C02 de N2 est ainsi confirmé et complété. **Proposition.** Après arbitrage, aligner la fiche et le chapô sur les producteurs, consommateurs et conditions effectives de chaque sens.

- **N5-07 · AF-11 / AF-05 / AF-07 / AF-14 · S · absent de l’AF** · `DOC/AF/AF_Partie-11_Fonction_Translation_v2.4.md:183` comme ancre de la barrière frein, `DOC/AF/AF_Partie-05_Modes_Maintenance_v2.1.md:285–289` et `DOC/AF/AF_Partie-14_Fonction_Troubleshooting/TROUBLESHOOTING_Translation_M3_v1.0.md:150–151` · `CODE/M_MAIN/PRG_06_Outputs.st:521–532` et `CODE/J_SUPERVISION/_TYPES/3_CYCLE_ET_MODES/ST_MaintenanceN2Cmd.st:24` · **Constat.** Le commit de référence ajoute une branche de desserrage M3 sur le niveau du bouton N2, conditionnée par le mode et les deux retours matériels boucle AU/contacteur. Cette branche est combinée à la commande du frein **après** `instTranslationOutputInterlockM3`. Les commandes variateur restent issues de cet interlock. Le défaut surveillé par la barrière documentée ne suffit donc pas à expliquer la valeur finale de `M3_BrakeRelease_RQ`. **Proposition.** Faire statuer l’exploitant sur la garde de cette commande de maintenance, notamment lors d’une coupure métier ou du retour des conditions avec une demande encore présente. Répercuter la décision dans les parties concernées.

### Autres parties examinées

- **N5-08 · AF-04 · B · absent de l’AF** · `DOC/AF/AF_Partie-04_Mode_SemiAuto_Sequenceur_v2.3.md:152–157` · `CODE/M_MAIN/PRG_03_Modes_Cycle.st:57–59` et `:187–203` · **Constat.** Le scénario nominal déroule la sélection P1 et la suite du cycle. En amont, le code compose une condition de posture initiale à partir de la zone haute, de l’état qualifié de la benne et de l’absence de position Maintenance stable. L’option `TglRelaxSemiAutoStart` élargit la fenêtre utilisée pour la comparaison M1 et permet de satisfaire la qualification benne à partir de la zone haute. Ce contrat de démarrage manque au scénario. **Proposition.** Documenter la posture initiale, le comportement de l’option et la distinction entre acceptation du départ et validation ultérieure du déplacement vers P1.

- **N5-09 · AF-06 / AF-04 / AF-10 · S · absent de l’AF comme ID dédié** · `DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:284`, `:301`, `:314` et `:335–351` · `CODE/M_MAIN/PRG_03_Modes_Cycle.st:116`, `:235`, `CODE/F_MODES/FB_Modes.st:159` et `CODE/M_MAIN/PRG_04_Treuils_Benne.st:986–987`, `:1060–1061` · **Constat.** AF-06 annonce que `EncoderIncoherent` entraîne le refus du semi-auto et signale plus loin l’absence de ce câblage. Les deux appels Modes contrôlés construisent `EncoderFaultPresent` à partir de l’état bus. Les appels Safety treuil examinés reçoivent `EncoderAvailable`. Le refus du semi-auto sur la seule incohérence avec bus opérationnel est **non implémenté par cette entrée au commit 3ab2e958**. Ce résultat porte sur ces chemins précis et laisse ouverte la vérification des autres barrières de cycle. **Proposition.** Conserver l’exigence et soumettre le scénario à l’exploitant. Vérifier séparément le refus de sélection, l’inhibition d’un départ et l’arrêt en cours de cycle.

- **N5-10 · AF-06 · A · absent de l’AF comme ID dédié** · `DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:4`, `:166`, `:584` · `CODE/M_MAIN/PRG_02_Acquisition.st:11` · **Constat.** L’AF conserve le statut « déprécié, non supprimé » pour `FB_Input`. `git grep -n -E 'FUNCTION_BLOCK FB_Input|PRG_01_Inputs_LD' 3ab2e958 -- CODE/` n’a renvoyé aucune ligne. `PRG_02_Acquisition` est bien présent. Ce contrôle complète C06 de N2 sur le code versionné. **Proposition.** Mettre à jour le statut des objets et pointer vers la qualification effective de `PRG_02`.

- **N5-11 · AF-12 · A · F12.02** · `DOC/AF/AF_Partie-12_Fonction_Diagnostic_v1.4.md:367–368` · `CODE/C_DIAG_RESEAUX/FB_Diag_Ethercat.st:103–119` · **Constat.** Le chapô indique que `ResetEdge.Q` n’est jamais lu. Le code l’utilise pour acquitter `ErrorId` et `StateAtError` d’un équipement revenu en ligne, avec une branche distincte pour `ResetTransient`. **Proposition.** Actualiser le TBD et préciser les deux acquittements et leurs conditions. Vérifier les renvois vers les fiches v1.1 relevés par N2 C07 lors de la même revue documentaire.

- **N5-12 · AF-12 · C · F12.02 / TC-P12-020** · `DOC/AF/AF_Partie-12_Fonction_Diagnostic/FB_Diag_Ethercat_v1.1.md:80–92` · `CODE/C_DIAG_RESEAUX/FB_Diag_Ethercat.st:149` · **Constat.** La perte liaison M2 positionne `16#0030`, soit les bits 4 et 5, alors que le mapping attendu dans la fiche est `16#0040`, bit 6. Le défaut déjà documenté est toujours présent au commit cible. **Proposition.** Conserver le mapping attendu et la mention de l’écart jusqu’à traitement de T159. Vérifier le détail par équipement et la synthèse globale séparément.

- **N5-13 · AF-13 · A · absent de l’AF comme ID dédié pour le renvoi** · `DOC/AF/AF_Partie-13_Fonction_Simulation/FB_SimBench_v1.0.md:106`, `DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.0.md:44–51` et `DOC/AF/AF_Partie-13_Fonction_Simulation/FB_Sim_Joystick_v1.1.md:56–67` · `CODE/L_SIMULATION/FB_Sim_Joystick.st:17–25` et `CODE/L_SIMULATION/FB_SimBench.st:770–795` · **Constat.** Le code sépare les gestes automatiques et les stimuli manuels. La façade impose des stimuli neutres et un bouton relâché pour produire le permis de démarrer un geste automatique. Le renvoi de `FB_SimBench` pointe vers la fiche v1.0 qui décrit le forçage libre. Le code appuie la description v1.1 sur ce point et complète N2 C05. **Proposition.** Corriger le renvoi textuel et vérifier que les deux modes de simulation sont décrits à leur point d’entrée réel.

## Couverture restante

- **AF-01, AF-03, AF-09, AF-10, AF-11** · Chaînes ciblées examinées dans l’ordre demandé. Restent notamment la revue exhaustive des transitions AU, des autres profils FB, des consommateurs Homing et de chaque défaut mécanique et interlock mouvement.
- **AF-04, AF-05, AF-06, AF-07, AF-12, AF-13, AF-14** · Couverture partielle sur les thèmes ancrés. Pour AF-05, AF-07 et AF-14, la couverture se limite au chemin du frein M3 et à ses points de documentation. Le délai de 500 ms de la barrière frein indiqué par AF-14 a été retrouvé dans `CODE/I_TRANSLATION/FB_TranslationOutputInterlock.st:89–93`.
- **AF-02, AF-08** · Couverture fonctionnelle non effectuée. Contrôles ponctuels seulement sur la frontière de `PRG_06` et le contrat de sortie de `FB_Joystick`. Aucun verdict de conformité par partie.
- Les renvois purement documentaires de N2 C08 à C10 restent dans la revue N2. La clôture de M1 demande la couverture des exigences restantes et la revérification indépendante prévue par AC1.

## SIGNALEMENTS_T427-N4

- **N4-01 · Ordre du Reset et portée de l’acquittement.** `DOC/STDS/CODE_QUALITY_STANDARDS.md:410–411` exige un `Reset` effectif hors `Enable`. L’ordre générique à `:569–570` place les gates avant le Reset. N5-02 fournit un cas concret de traitement local dépendant d’`Enable`. Préciser dans le standard l’ordre de traitement avant un retour anticipé et les règles distinctes pour le socle défaut et les mémoires métier.
- **N4-02 · Statut de `FB_Input`.** Le standard parle d’un bloc retiré à `DOC/STDS/CODE_QUALITY_STANDARDS.md:741`, tandis qu’AF-06 le dit « non supprimé » à `DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:584`. La recherche dans `CODE/` au commit de référence appuie le statut « retiré » sur ce périmètre. Voir N5-10.