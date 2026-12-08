🛑 S-01 · Desserrage des freins en N2  
📄 L'AF dit    : La barrière finale commande le frein et les permis de sécurité restent applicables.  
⚙️ Le code fait : En N2, une demande maintenue peut ouvrir les freins M1/M2/M3 après la barrière finale si la boucle AU et le contacteur sont fermés. Certains permis treuil sont dérogés. `Outputs_500` mélange demande et sortie finale. — `CODE/M_MAIN/PRG_06_Outputs.st:371`, `:521` · `CODE/M_MAIN/PRG_04_Treuils_Benne.st:1263` · `CODE/J_SUPERVISION/FB_TroubleshootingView.st:419`  
🔎 Preuve MES  : `3ab2e958` consigne l’essai du frein M3 à l’IHM locale. Une descente de M1 sous charge est mesurée lors du desserrage. `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261118.md:151`  
💡 Proposition : À VOIR — L’ouverture volontaire a été essayée. Le comportement pendant une coupure métier et au retour de puissance avec bouton maintenu reste à arbitrer.  
🔗 Écarts regroupés : N5-07, N5-A22, N5-B33, N5-B51  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-02 · Butées et permis M3  
📄 L'AF dit    : Les permis suivent le sens réel et les capteurs. La fiche et le chapô donnent deux chronologies différentes pour le dépassement de butée.  
⚙️ Le code fait : Après 1,5 s en butée, la cause 6 peut demander `SafeStop` et `PowerCutOff` même à 0 Hz. L’inversion du mot peut croiser les permis. Trémie pleine, accès N1/N2 et jetons de position modifient aussi les autorisations. — `CODE/I_TRANSLATION/FB_Safety_Translation.st:196` · `CODE/I_TRANSLATION/FB_TranslationOutputInterlock.st:84` · `CODE/M_MAIN/PRG_05_Translation.st:241`, `:449`, `:561`  
🔎 Preuve MES  : Cause 6 reproduite à 0 Hz. Arrêt Trémie validé sur un parcours distinct, avec bypass de coupure actif sur `Suivi_103`. `DOC/WFLOW/MISE_EN_SERVICE/REVUE_T417-C_MES_20261117.md:127–129`  
💡 Proposition : À VOIR — Arbitrer le veto par sens, puis le déclencheur et le délai d’escalade. L’essai Trémie ne couvre pas l’inversion des permis.  
🔗 Écarts regroupés : N5-05, N5-06, N5-A40, N5-A43, N5-B20  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-03 · Bypass de la chaîne AU  
📄 L'AF dit    : Le bypass de redondance peut ignorer la demande de coupure métier et supprimer les échecs d’armement.  
⚙️ Le code fait : Les bypass A/B sautent leurs tests respectifs. Deux autres bypass neutralisent la coupure métier. La chute de boucle et le délai de confirmation peuvent encore faire échouer l’armement. — `CODE/B_AU_SECURITE/FB_Safety_EmergencyManagement.st:210`, `:417`  
🔎 Preuve MES  : Bypass A observé actif, B et redondance globale inactifs le 17/11. L’exploitant signale le 18/11 que la coupure ne peut toujours pas rester active sans déclenchement intempestif. `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261117.md:284` · `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261118.md:206`  
💡 Proposition : À VOIR — La séparation des bypass est voulue dans le code. Leur configuration durable en service reste ouverte.  
🔗 Écarts regroupés : N5-01, N5-A04  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-04 · Réarmement de la chaîne AU  
📄 L'AF dit    : Acquittement et armement sont deux gestes distincts. Elle prévoit une garde de 5 s après échec et une reprise sans nouveaux tests A/B après AU physique seul.  
⚙️ Le code fait : Il peut traiter les deux fronts au même scan, un Reset peut lever la garde avant terme et une nouvelle demande après AU physique repasse par les tests A/B selon les bypass. — `CODE/B_AU_SECURITE/FB_Safety_EmergencyManagement.st:197`, `:268`, `:299`, `:515`  
🔎 Preuve MES  : `Suivi_102` rapporte un réarmement AU après 5,50 s. La revue demande de vérifier les relais matériels. `DOC/WFLOW/MISE_EN_SERVICE/REVUE_T417-C_MES_20261117.md:128–131`  
💡 Proposition : À VOIR — Déterminer ce qui se réarme sans geste et fixer les gestes et délais requis avant toute remise en mouvement.  
🔗 Écarts regroupés : N5-A01, N5-A02, N5-A03  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-05 · Mémoires effacées par bypass  
📄 L'AF dit    : Un défaut mémorisé exige un front de Reset après disparition de sa cause.  
⚙️ Le code fait : `BypassGlobal` suffit à effacer des mémoires locales des treuils et de M3, ainsi que leurs causes vives. La surveillance M3 est aussi désactivée en `DISABLE`. — `CODE/H_TREUILS_BENNE/FB_Safety_Winch.st:189`, `:488` · `CODE/I_TRANSLATION/FB_Safety_Translation.st:102`, `:225`, `:240`  
🔎 Preuve MES  : aucune trouvée pour la conservation des mémoires et le retour de bypass.  
💡 Proposition : AF — Le commentaire justifie la purge des causes vives. L’effacement des mémoires de sécurité sans front reste sans justification établie.  
🔗 Écarts regroupés : N5-04, N5-A39  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-06 · Reprise et sauts de cycle  
📄 L'AF dit    : La reprise exige un nouveau `StartCycle`. Le saut d’étape exige un contexte de mise en service et un geste distinct de confirmation.  
⚙️ Le code fait : Un front homme-mort peut autoriser la reprise. `ResumeAfterFault` peut acquitter puis remettre le cycle en attente. Un saut valide annule cette attente. — `CODE/G_CYCLE/FB_CycleSemiAuto.st:571`, `:681`, `:808`, `:841`  
🔎 Preuve MES  : `Suivi_102` comporte un AX14 forcé. Le commit `03dd7ca5` explicite le saut immédiat et porte la mention `NON TESTE MACHINE`. `DOC/WFLOW/MISE_EN_SERVICE/REVUE_T417-C_MES_20261117.md:128`  
💡 Proposition : À VOIR — Fixer le geste qui autorise la reprise et les conditions du saut. La trace établit l’usage du forçage, avec une couverture partielle de ses gardes.  
🔗 Écarts regroupés : N5-B12, N5-B14  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-07 · Gardes du cycle semi-auto  
📄 L'AF dit    : Elle prévoit des sanctions à l’attente d’arrêt et aux écarts de mouvement, une inhibition limitée et un état Kobold associé au fond.  
⚙️ Le code fait : Il confirme l’arrêt avant plongée, mais neutralise plusieurs sanctions, dont celle à 5 s. Le toggle peut inhiber le contrôle de hauteur AX2. M3 est limité à AX2/AX14 et Kobold qualifie d’abord l’immersion, puis le fond au retour bas. — `CODE/G_CYCLE/FB_CycleSemiAuto.st:319`, `:408`, `:429`, `:475`, `:529` · `CODE/M_MAIN/PRG_05_Translation.st:403`  
🔎 Preuve MES  : `ebf86231` et `dcf110e1` tracent les désactivations. `Suivi_103` couvre un trajet AX14 vers AX2. `DOC/WFLOW/MISE_EN_SERVICE/REVUE_T417-C_MES_20261117.md:129`  
💡 Proposition : À VOIR — Décider quels contrôles et replis doivent être actifs à chaque étape, en particulier le contrôle de hauteur AX2.  
🔗 Écarts regroupés : N5-B09, N5-B10, N5-B13, N5-B16, N5-B26  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-08 · Validation des références codeurs  
📄 L'AF dit    : Preset centre-plage confirmé, cible M2 fondée sur une référence M1 fiable et validation de la benne à l’arrêt après succès des deux axes.  
⚙️ Le code fait : Il réécrit le brut courant et peut confirmer à 50 ms sur relecture inchangée. Le chemin unitaire peut partir hors TOP, la cible dynamique M2 ne vérifie pas la fiabilité M1 et des confirmations benne peuvent être publiées avant succès conjoint. — `CODE/E_CODEURS/FB_Encoder_Homing.st:215`, `:246`, `:257` · `CODE/M_MAIN/PRG_02_Acquisition.st:565` · `CODE/H_TREUILS_BENNE/BENNE/FB_Bucket.st:381`  
🔎 Preuve MES  : Les persistantes montrent un référencement refait. Elles documentent le résultat publié et laissent les gardes de la transaction à vérifier. `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261118.md:207`  
💡 Proposition : À VOIR — Fixer la preuve minimale d’écriture et de relecture, puis les conditions des confirmations provisoire, ouverte et fermée.  
🔗 Écarts regroupés : N5-03, N5-A11, N5-A12, N5-A14, N5-A17, N5-A36, N5-B21  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-09 · Fiabilité des mesures de mouvement  
📄 L'AF dit    : L’incohérence et le re-homing requis bloquent le semi-auto. Les bascules de mode exigent un arrêt confirmé et M3 doit être neutralisé à la perte de hauteur autorisée.  
⚙️ Le code fait : L’entrée défaut du cycle lit le bus, le re-homing alimente un diagnostic et la vitesse PDO peut valoir zéro sans être valide. Des bascules dérogent à l’arrêt, le jog benne N1 a ses propres limites et M3 peut décélérer après perte de hauteur. — `CODE/M_MAIN/PRG_03_Modes_Cycle.st:116`, `:235` · `CODE/F_MODES/FB_Modes.st:159`, `:226` · `CODE/E_CODEURS/FB_Encoder_SpeedMeasure.st:33` · `CODE/M_MAIN/PRG_04_Treuils_Benne.st:916` · `CODE/I_TRANSLATION/FB_Translation.st:298`  
🔎 Preuve MES  : Perte EtherCAT essayée. `ada99253` trace la levée de doute sans `HomingPermit`. Aucune preuve trouvée pour l’incohérence avec bus opérationnel. `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261118.md:193`, `:218`  
💡 Proposition : À VOIR — Définir où la mesure invalide ou suspecte doit refuser un départ, bloquer une bascule ou arrêter un mouvement en cours.  
🔗 Écarts regroupés : N5-09, N5-A13, N5-A16, N5-A41, N5-B17, N5-B18, N5-B19  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-10 · Surveillances mécaniques des treuils  
📄 L'AF dit    : Elle fixe les critères de perte CAN, de dépassement TOP, de non-mouvement et de désynchronisation, ainsi que les protections conservées au référencement.  
⚙️ Le code fait : Il sépare la perte CAN de Méca B, utilise deux voies TOP et mesure la course cumulée pour Méca G. La fenêtre de référence inhibe plusieurs contrôles et la synchro possède des gardes N2 et des exceptions de palier. — `CODE/H_TREUILS_BENNE/FB_Safety_Winch.st:253`, `:346`, `:382`, `:455` · `CODE/H_TREUILS_BENNE/FB_SyncContactor.st:97`  
🔎 Preuve MES  : Seuils synchro 3/6/7 m relevés et délai TOP de 2 s décidé. Ces pièces couvrent le réglage et la décision, avec une couverture partielle du déclenchement. `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261117.md:257` · `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261118.md:175` · `0e11d336`  
💡 Proposition : À VOIR — Fixer les protections qui restent actives pendant le référencement et en N2, puis les conditions de passage de l’alerte à l’arrêt ou à la coupure.  
🔗 Écarts regroupés : N5-A25, N5-A26, N5-A27, N5-A28, N5-A30, N5-A31  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-11 · Freins et contacteurs treuils  
📄 L'AF dit    : Le retour frein précède les relais et paliers, leur retombée est simultanée et le cadenceur borne ses entrées. Les délais prescrits divergent selon les fiches.  
⚙️ Le code fait : Le relais de sens commande le frein, surveillé à 500 ms. À l’arrêt, le sens peut rester tenu après les paliers. Reprise frein à 500 ms, fenêtre de sens 500/700 ms, délais direction/paliers distincts et cadenceur sans bornage local. — `CODE/H_TREUILS_BENNE/FB_WinchOutputInterlock.st:221`, `:276`, `:442`, `:487` · `CODE/M_MAIN/PRG_04_Treuils_Benne.st:1556` · `CODE/H_TREUILS_BENNE/FB_WinchStepShaper.st:39`  
🔎 Preuve MES  : Une bascule AX10B→AX11 a été mesurée à 21 ms. Le chronogramme complet frein, relais et paliers reste à établir. `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20260923.md:25`  
💡 Proposition : À VOIR — Arbitrer le chronogramme de démarrage, d’arrêt et d’inversion, ainsi que le bloc responsable du bornage des paliers.  
🔗 Écarts regroupés : N5-A19, N5-A20, N5-A21, N5-A23, N5-A24  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-12 · Arrêt et inversion M3  
📄 L'AF dit    : Méca A à 1 s, Méca B sur le mot d’état et le retour frein, neutralisation locale à la perte de puissance et inversion immédiate à vitesse nulle.  
⚙️ Le code fait : Méca A attend 7 s sur la fréquence, Méca B utilise fréquence et retour frein. La perte de puissance est traitée en amont et en sortie finale. L’inversion directe attend la rampe basse, la fréquence basse et 200 ms. — `CODE/I_TRANSLATION/FB_Safety_Translation.st:165`, `:181` · `CODE/I_TRANSLATION/FB_Translation.st:150`, `:252` · `CODE/I_TRANSLATION/FB_TranslationOutputInterlock.st:70`  
🔎 Preuve MES  : `9cfccb45` trace le GO pour 7 s et précise l’absence de trace terrain. `Suivi_102` couvre l’arrêt Trémie. `DOC/WFLOW/MISE_EN_SERVICE/REVUE_T417-C_MES_20261117.md:128`  
💡 Proposition : À VOIR — Fixer les critères d’immobilité et la réaction à une perte de puissance pendant l’arrêt ou l’inversion.  
🔗 Écarts regroupés : N5-A37, N5-A38, N5-A46, N5-A47  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-13 · Acquittement des défauts  
📄 L'AF dit    : Le front de Reset agit indépendamment d’`Enable`, après disparition de la cause.  
⚙️ Le code fait : Les niveaux IHM sont agrégés avant détection du front. L’AU et les barrières finales peuvent ignorer un front hors autorisation. M3 peut accepter son acquittement avant le retour frein et le joystick peut effacer sa cause locale sur niveau Reset. — `CODE/M_MAIN/PRG_07_Supervision.st:135` · `CODE/B_AU_SECURITE/FB_Safety_EmergencyManagement.st:197` · `CODE/H_TREUILS_BENNE/FB_WinchOutputInterlock.st:142` · `CODE/I_TRANSLATION/FB_TranslationOutputInterlock.st:70`, `:110` · `CODE/D_JOYSTICK/FB_Joystick.st:134`  
🔎 Preuve MES  : aucune trouvée pour les fronts chevauchés, reçus hors puissance ou reçus avant le retour à l’état sain.  
💡 Proposition : AF — Le frein M3 accepte un Reset avant disparition de la cause et la calibration traite un niveau malgré le front prescrit. Le neutre et une nouvelle demande restent exigés pour le frein M3.  
🔗 Écarts regroupés : N5-02, N5-A07, N5-A42, N5-B03, N5-B35  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-14 · Joystick et pertes réseau  
📄 L'AF dit    : Permis joystick immédiat, anti-inversion sur les deux axes, états réseau invalidés à la perte et `SafeStop` sur perte du heartbeat.  
⚙️ Le code fait : Le permis arrive du scan précédent. Y peut déroger à l’anti-inversion et la perte CAN le réinitialise. `Online` peut rester vrai, le bypass maître EtherCAT est forcé à `FALSE` et le heartbeat peut être déclaré sain avant sa première transition. — `CODE/M_MAIN/PRG_02_Acquisition.st:269`, `:497` · `CODE/D_JOYSTICK/FB_Joystick.st:156`, `:189` · `CODE/C_DIAG_RESEAUX/FB_Diag_CanOpen.st:93` · `CODE/C_DIAG_RESEAUX/FB_Diag_IhmHeartbeat.st:51`  
🔎 Preuve MES  : Joystick absent avec `SafeStop` observé. Le scénario IHM figée avec bouton tenu en N2 a été étudié et reste sans essai consigné. `DOC/WFLOW/MISE_EN_SERVICE/REGISTRE_Suivi_MiseEnService_20261118.md:73`, `:156–190`  
💡 Proposition : À VOIR — Fixer quand la source de commande est déclarée saine au démarrage et quels gestes sont exigés après rétablissement du bus.  
🔗 Écarts regroupés : N5-B06, N5-B32, N5-B36, N5-B38, N5-B39  
✍️ Votre choix : CODE / AF / À VOIR

🛑 S-15 · Frontières du banc simulé  
📄 L'AF dit    : Le banc agit sur les entrées, préserve les protections et reproduit la boucle AU à partir des deux voies A/B.  
⚙️ Le code fait : Le banc écrit des bypass métier, peut substituer des boutons M3 hors du domaine Translation et calcule une boucle AU temporisée indépendamment de la conjonction A/B. — `CODE/M_MAIN/PRG_07_Supervision.st:374` · `CODE/M_MAIN/PRG_05_Translation.st:373` · `CODE/L_SIMULATION/FB_Sim_Safety.st:95`  
🔎 Preuve MES  : aucune trouvée pour l’isolement électrique des sorties terrain ou l’équivalence du modèle A/B avec la chaîne réelle.  
💡 Proposition : À VOIR — Fixer les combinaisons réel/simulé admises, la restauration des bypass et les essais que le modèle AU peut couvrir.  
🔗 Écarts regroupés : N5-B41, N5-B44  
✍️ Votre choix : CODE / AF / À VOIR

### Reclassements A/B

- **N5-A29 · B** — Documenter la branche dédiée de survitesse mémorisée dans le `SafeStop`. L’écart porte sur l’exhaustivité de la formule AF. Le masque `PowerCutOff` correspond à la fiche. `665e1429` · `CODE/H_TREUILS_BENNE/FB_Safety_Winch.st:572`
- **N5-B11 · A** — L’interdiction AF du palier 5 est périmée pour la dérogation T291-A en AX4–AX7. M1 au palier 4 et M2 au palier 5 ont été validés sur machine avec plafond commun à 4. `DOC/WFLOW/TROUBLESHOOTING/FICHES/TROUBLESHOOTING_T291A_M2_Palier5_Bloque_20260915.md:69–78`
- **N5-B23 · A** — Le §3bis attribue encore le référencement à `PRG_04`. Le §3ter acte déjà `PRG_02`, confirmé par les appels et les écritures de preset. `DOC/AF/AF_Partie-06_Acquisition_Qualification_IO_v2.4.md:317–326` · `CODE/M_MAIN/PRG_02_Acquisition.st:541`, `:695`, `:749`
- **N5-B47 · A** — Le guide cite un identifiant retiré et un raccordement obsolète. La demande M3 atteint la gestion AU dans le ST. Le déclenchement intempestif observé reste traité en S-02. `CODE/M_MAIN/PRG_06_Outputs.st:553–564` · `DOC/WFLOW/MISE_EN_SERVICE/REVUE_T417-C_MES_20261117.md:127–131`

Sources consultées le 8 décembre 2026 à 14 h 53–14 h 56, heure de Paris. `AGENTS.md`, `subagent_preamble.md`, les trois matrices N5, les passages cités des documents de mise en service et de troubleshooting, `DOC/VERSION_HISTORY.md`, l’historique Git et le ST au commit `3ab2e958`. La référence v0.7.49 couvre le ST. L’état actuel des réglages persistants et le câblage terrain restent hors de cette vérification.

**Bilan — 68 écarts S d’origine · 4 reclassés A/B (3 A, 1 B) · 15 cartes couvrant 64 écarts · IDs non traités : aucun.**
---

## Décisions exploitant — 2026-12-08 (recueillies par CC01)

- **S-05 · Mémoires effacées par bypass → AF.** « Un bypass ne doit pas effacer un défaut. C'est un fait. »
  Les bypass sont forcés par l'exploitant pour la mise en service, et non utilisés en exploitation. L'AF reste inchangée
  sur ce point ; le comportement du code (`BypassGlobal` efface les mémoires des treuils et de M3) est un **défaut à corriger**
  dans une tâche code ultérieure (avec un garde-fou, règle `fix:` + `guard:`).
- **S-13 · Acquittement des défauts → CODE (acceptable).** Une tentative de Reset alors que la cause est présente est
  normale : le défaut retombe. Vérifié pour le frein M3 : après le front de Reset, `instCauses[0].Active := BrakeTimeoutCause
  OR NOT BrakeTimeoutAck` maintient le défaut actif tant que la cause persiste (`FB_TranslationOutputInterlock.st:110-115`).
  Exception rappelée par l'exploitant : un défaut qui escalade en arrêt d'urgence interdit toute nouvelle tentative, sauf
  bypass actif (bypass à désactiver).
- **S-01 à S-04, S-06 à S-12, S-14, S-15 → hors AF.** Sujets en cours d'étude sur la machine réelle et en simulation.
  Ils n'entrent pas dans l'AF, qui ne décrit que le comportement validé et testé. Ils restent suivis dans les dossiers des
  tâches concernées (T417, T417-C, T377…).
- **Règle générale (contrat N5 amendé) :** l'AF ne contient que ce qui a été validé et testé sur machine.
