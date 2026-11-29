"""R29 (2026-11-29, E0.7) : AC-X.2 reecrit — suites CIBLEES PAR FICHIER, etat isole.
L'ancienne redaction (suite pytest complete) contredit la regle AGENTS anti-saturation.
Usage unique : python TOOLS/AGENT_SUPERVISOR/tests/rewrite_acx2_20261129.py
"""
from pathlib import Path

path = Path(__file__).resolve().parents[3] / 'DOC/WFLOW/TASKS/T429_AGENT_SUPERVISOR/T429_AGENT_SUPERVISOR_CONTRAT_FIABILISATION_20261109_v1.0.yaml'
text = path.read_text(encoding='utf-8')
old_statement = '"Toutes les suites passent en fin de lot : pytest, test_ui.mjs (normal + deep link), npm test du plugin, git diff --check."'
new_statement = ('"Suites CIBLEES PAR FICHIER vertes en fin de lot (jamais pytest global, regle AGENTS) : '
                 'chaque fichier de test touché ou couvrant les critères du lot, lancé sur état/port isolés '
                 '(conftest interdit 8081/8082 et l\'état réel, `-x --tb=short`), plus test_ui.mjs, '
                 'ui_layout_check.mjs, npm test du plugin et git diff --check."')
old_verified = ('"py -3.13 -m pytest TOOLS/AGENT_SUPERVISOR/tests -q ; node TOOLS/AGENT_SUPERVISOR/tests/test_ui.mjs ; '
                'node TOOLS/AGENT_SUPERVISOR/tests/ui_layout_check.mjs ; (cd TOOLS/AGENT_SUPERVISOR/poc/vscode-notifier && npm test) — '
                'sorties des 4 commandes consignees"')
new_verified = ('"py -3.13 -m pytest <fichiers de test ciblés du lot> -q -x --tb=short ; node TOOLS/AGENT_SUPERVISOR/tests/test_ui.mjs ; '
                'node TOOLS/AGENT_SUPERVISOR/tests/ui_layout_check.mjs ; (cd TOOLS/AGENT_SUPERVISOR/poc/vscode-notifier && npm test) — '
                'sorties des commandes consignees dans PREUVES/"')
changed = text.count(old_statement)
text = text.replace(old_statement, new_statement)
text = text.replace(old_verified, new_verified)
path.write_text(text, encoding='utf-8')
print('AC-X.2 reecrit :', changed, 'declaration(s)')
