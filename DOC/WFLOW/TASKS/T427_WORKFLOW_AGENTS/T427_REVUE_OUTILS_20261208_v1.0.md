# T427 — Revue de TOOLS

Revue du 8 décembre 2026 sur `28b99450`. Git recense **1 242 fichiers suivis**, dont un index et 14 dossiers. Tous sont présents. Les décisions ci-dessous portent sur les outils et les candidats vérifiés. Les autres fichiers restent à examiner lors du tri détaillé.

## Décision par outil

- **AGENT_SUPERVISOR — Garder.** Le service répond sur 8082 et le Task Manager sait le démarrer. La pause de T429 concerne le chantier d’évolution. Elle ne suffit pas à justifier un retrait du service ou du prototype VS Code référencé par le contrat. [Utilisation du Superviseur](../../../../TOOLS/AGENT_SUPERVISOR/README.md)
- **AGENT_WORKFLOW — Garder et clarifier les responsabilités.** Les hooks, les scripts projet et le runner sont utilisés. Les hooks appellent directement G200 et G390. Corriger d’abord G500 et générer un inventaire depuis le runner. Décider ensuite où déplacer les gates avec leurs dépendances. [Runner](../../../../TOOLS/AGENT_WORKFLOW/scripts/run_all_gates.py) · [Hook commun](../../../../TOOLS/AGENT_WORKFLOW/scripts/hook_entry.py)
- **CMD_PATH_VIEWER — Garder et actualiser les ancrages.** Le recalcul sur les fichiers actuels donne 23 ancrages conformes, 24 divergents et 1 non ancrable. Le générateur reste utile pour indiquer quelles références doivent être revues. [Calcul de fraîcheur](../../../../TOOLS/CMD_PATH_VIEWER/verify_anchors.py)
- **COMPILER_ST2C_STruCpp — Garder.** Le moteur 0.6.2 est utilisé par le banc de tests. Une mise à jour doit être comparée sur ses scénarios avant de changer la version embarquée. [Compilateur](../../../../TOOLS/COMPILER_ST2C_STruCpp/README.md) · [Banc de tests](../../../../TOOLS/TEST_AUTO_CI/scripts/run_tests.py)
- **CONVERTER_ST2XML_PLCopenXML — Garder.** Il produit le bundle à importer dans CODESYS. Conserver ses tests et échantillons de référence. [Convertisseur](../../../../TOOLS/CONVERTER_ST2XML_PLCopenXML/README.md)
- **GRAFCET_GENERATOR — Corriger.** Le lanceur Auto aboutit alors que le HTML reste différent du JSON sur AX8 et AX9. Exiger une égalité après génération. Les diagrammes fonctionnels validés relèvent de l’AF. Une extraction ST peut servir au diagnostic, avec ses limites indiquées. [Lanceur et limites](../../../../TOOLS/GRAFCET_GENERATOR/README.md)
- **LINTER_ST — Garder autonome.** Il embarque STruCpp 0.6.3. Les deux exécutables ont des empreintes différentes et le linter a des contraintes propres. Corriger le numéro de version contradictoire dans son README avant d’envisager une mutualisation. [Version et autonomie](../../../../TOOLS/LINTER_ST/README.md)
- **OMNIDIAG — Garder.** Le Task Manager référence son générateur, sa base et son visualiseur. Le rapport peut signaler si la vue exportée a vieilli par rapport à ses entrées. [Intégration au Task Manager](../../../../TOOLS/TASK_MANAGER/task_server.py)
- **PLC_CSV_SNAPSHOT — Protéger.** Les 279 fichiers sous `RESULTS/` sont hors nettoyage automatique et hors liste de retraits. Pour les scripts et listes de variables, signaler les références et entrées manquantes. [Outil de capture](../../../../TOOLS/PLC_CSV_SNAPSHOT/README.md)
- **PROJECT_WORKSPACE — Garder et remettre le guide à jour.** `.vscode/sessions.json` appelle le lanceur mprocs. Le README évoque une copie `.vscode/terminals.json` absente de ce poste. Vérifier si Terminals Manager a encore des utilisateurs avant de retirer la configuration de secours. [Guide des terminaux](../../../../TOOLS/PROJECT_WORKSPACE/README.md)
- **SAMPLES_XML_CODESYS — Garder les XML, proposer le retrait du ZIP.** Le convertisseur charge les échantillons séparés. Les 24 entrées du ZIP ont une copie disponible, dont 20 identiques octet pour octet et 4 qui diffèrent seulement par les fins de ligne. Aucune entrée unique trouvée. [Consommateur des XML](../../../../TOOLS/CONVERTER_ST2XML_PLCopenXML/tests/conftest.py)
- **TASK_MANAGER — Garder.** HTTP 200 vérifié sur 8081. Il sert le catalogue des tâches et intègre le Superviseur et OmniDiag. [Task Manager](../../../../TOOLS/TASK_MANAGER/README.md)
- **TEST_AUTO_CI — Garder les scénarios, retirer seulement les copies prouvées.** Sur 114 fichiers suivis sous `RESULTS/`, 101 sont rangés sous `tests/`, dont 70 sources ST. La copie sous `reports/WINCH_INTEG_test.st` a la même empreinte que la source de test, consommée par le registre et G481. Candidat au retrait après vérification de sa régénération et visa. [Registre du banc](../../../../TOOLS/TEST_AUTO_CI/scripts/config/registry.yaml) · [Consommateur G481](../../../../TOOLS/AGENT_WORKFLOW/scripts/G481_check_winch_integ.py)
- **TWINBENCH — Garder en pause.** Le lanceur, le projet Control Win isolé, le modèle et le transport forment une chaîne cohérente. Examiner les prototypes individuellement au moment de la reprise, selon T304 et T314. [Structure TwinBench](../../../../TOOLS/TWINBENCH/README.md)

## État de TOOLS en un clic

Utiliser un script Python standard et une tâche VS Code **État de TOOLS** qui appelle la même commande que le terminal. La commande par défaut lit le dépôt et affiche un résumé, avec le détail sur demande. Aucune installation, génération de bundle ou connexion à l’automate.

1. **Entrée manquante** — Chemin déclaré du lanceur, du registre ou du hook, et preuve de son appel. Les usages humains ou externes restent à confirmer.
2. **Sortie désynchronisée** — Comparaison sur le contenu, avec les différences localisées. Le HTML Auto comparé au JSON est le premier cas vérifié.
3. **Copie candidate** — Empreinte identique, ou écart exclusivement de fins de ligne signalé séparément, chemin source et consommateur connu. Les tests, sauvegardes et traces gardent leur statut protégé.
4. **Version inattendue** — Comparaison à la version attendue *pour cet outil*. Deux versions différentes et déclarées peuvent être légitimes.
5. **Contrôle sauté** — Statut distinct et motif. Un verdict de réussite exige la commande exécutée, son code retour et sa sortie. G500 est le premier cas à corriger.

Pour chaque alerte, afficher le chemin, le constat, sa preuve et l’action à examiner. Un fichier sans référence statique est signalé **À vérifier**. Une référence requise absente relève d’une erreur. Une copie candidate reste informative. Toute suppression garde le visa utilisateur. Une éventuelle vérification des versions amont s’exécute sur demande, avec la source officielle de la version.

**Pilote en place** — La tâche VS Code **État de TOOLS** exécute `python -B TOOLS/audit_tools.py`. L’exécution réelle a retrouvé les 14 dossiers et 73 références statiques du runner, qualifié les deux copies et retrouvé la divergence du GRAFCET, avec le même statut Git avant et après. Les versions ont été confirmées avec `--versions`. Les gates portent explicitement la mention **ignoré** lors de cet audit. Le correctif G500 reste un chantier distinct. [Script](../../../../TOOLS/audit_tools.py) · [Tâche VS Code](../../../../.vscode/tasks.json)

## Séparation des domaines et interfaces

- **État de TOOLS** est un rapport de maintenance des outils sous `TOOLS/`, lancé depuis VS Code ou le terminal. Il ne fait pas le bilan général du projet.
- Le **Task Viewer** présente le catalogue des tâches et la santé de son serveur. L’**Orchestrator Viewer** présente le registre des agents et leurs verdicts. L’**Agent Supervisor** suit les sessions. Ces vues restent les interfaces de suivi des tâches et des agents.
- Un audit des standards, templates et conventions relèvera d’un outil documentaire dédié. Un audit du code PLC, de l’automatisme et des exigences machine relèvera d’outils dédiés à ce domaine.
- La revue du GRAFCET établit ici l’écart interne JSON/HTML et le défaut de rafraîchissement du générateur. L’observation séparée des états ST `AX10B_RACCORDEMENT_P1` et `AX15C_DUMP_REPOSITION` absents du JSON est un lien vers le périmètre PLC, à reprendre dans une revue distincte.

## Convention scripts — proposition à valider

La convention actuelle impose `GNNN_check_<nom>.py` aux gates et `snake_case.py` aux autres scripts. Elle nomme les fichiers, mais n’indique pas toujours leur rôle ni leur appelant.

- Garder des noms courts qui décrivent l’action et l’objet. Le dossier indique le domaine. Le point d’entrée courant est `TOOLS/audit_tools.py`, appelé par `.vscode/tasks.json`.
- Ajouter une fiche compacte aux scripts maintenus avec `role`, `lifecycle`, `owner`, `purpose`, `called_by`, `inputs`, `outputs`, `side_effects`, `dependencies`, `docs` et `replacement` lorsqu’il y a lieu.
- Distinguer les commandes utilisables directement (`entrypoint`), les contrôles (`gate`), les lanceurs (`launcher`) et les modules internes (`worker` ou `library`). Le catalogue relie le point d’entrée à ses workers et dépendances, et signale les chemins manquants ou les scripts sans appelant connu.
- Employer des états simples tels que `active`, `experimental` et `deprecated`, avec le chemin de remplacement lorsqu’il existe. L’audit signale les candidats, le nettoyage reste manuel.
- Garder un index central navigable dans `TOOLS/README.md`. N’ajouter un manifeste machine que si l’inventaire automatisé en a besoin, pour éviter deux sources de vérité.
- Cette proposition reprend les rôles d’entry point documentés par Python, l’aide immédiate recommandée par les CLI Guidelines et les champs d’ownership, de lifecycle et de dépendances utilisés par les catalogues de composants. [Python Packaging User Guide](https://packaging.python.org/en/latest/specifications/entry-points/) · [CLI Guidelines](https://clig.dev/) · [Backstage Catalog Descriptor](https://backstage.io/docs/features/software-catalog/descriptor-format/)

Revue locale et vérification contradictoire par Claude Code, Antigravity et DeepSeek via Ollama. Les agents ont proposé les critères. Les constats ci-dessus proviennent des lectures et commandes locales.
