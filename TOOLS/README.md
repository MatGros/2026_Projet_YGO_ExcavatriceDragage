# TOOLS — Outils du projet

L’inventaire et les désignations des outils sont disponibles dans le rapport **État de TOOLS**.

## 🚀 Utilisation rapide

### [Audit local des outils](audit_tools.py)

Depuis VS Code, lancer la tâche **État de TOOLS**. Depuis un terminal à la racine du dépôt :

```powershell
python -B TOOLS/audit_tools.py
python -B TOOLS/audit_tools.py --markdown
python -B TOOLS/audit_tools.py --json
python -B TOOLS/audit_tools.py --versions
```

Le rapport présente d’abord les actions proposées, puis les fiches des dossiers et des scripts à la racine de `TOOLS/`. Les volumes additionnent les tailles des fichiers présents, suivis par Git ou locaux non ignorés. Les fichiers suivis manquants sont comptés séparément.

Les liens locaux des README et les chemins statiques du runner fournissent des preuves de référence. **À vérifier** invite à confirmer les usages manuels, dynamiques ou externes. Le nettoyage reste soumis à la décision de l’exploitant. L’audit se déroule en lecture seule.

- `0` — Aucune action **Corriger**.
- `1` — Au moins une action **Corriger**.
- `2` — Audit interrompu ou arguments invalides.

## Autres points d’entrée

- [Workflow, gates et génération des bundles](AGENT_WORKFLOW/README.md)
- [Tests CI et banc d’animation](TEST_AUTO_CI/README.md)
- [Conversion PLCopenXML](CONVERTER_ST2XML_PLCopenXML/README.md)
- [Compilateur STruCpp du banc de tests](COMPILER_ST2C_STruCpp/README.md) et [linter ST](LINTER_ST/README.md)
- [Terminaux et configuration VS Code](PROJECT_WORKSPACE/README.md)
- [Task Manager](TASK_MANAGER/README.md) et [OmniDiag](OMNIDIAG/README.md)
- [Acquisition et listes de variables PLC](PLC_CSV_SNAPSHOT/README.md)

Depuis la racine du dépôt, ces commandes couvrent les contrôles et la génération courants.

```powershell
python TOOLS/AGENT_WORKFLOW/scripts/run_all_gates.py
python TOOLS/AGENT_WORKFLOW/scripts/G200_check_linkage.py --report
python TOOLS/AGENT_WORKFLOW/scripts/generate_codesys_bundle.py .
python TOOLS/AGENT_WORKFLOW/scripts/run_all_gates.py --codesys-log build.log --strict
```

Le contrôle CODESYS utilise le journal exporté après le build manuel. Les outils gardent leur historique de versions dans le [journal du projet](../DOC/VERSION_HISTORY.md).

La baseline `AGENT_WORKFLOW/config/naming_baseline.json` se régénère avec G110 quand le nommage ST évolue. Le diagramme `AGENT_WORKFLOW/config/workflow_diagram.json` est maintenu manuellement. Le Task Viewer intègre ses propres données dans `defaultTasks`.
