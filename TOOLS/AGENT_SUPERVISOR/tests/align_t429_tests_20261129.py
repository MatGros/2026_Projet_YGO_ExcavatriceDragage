"""R29 (2026-11-29) : alignement des 2 dernieres assertions sur les renommages
TERMES du 23/11 (SESSION D'ORCHESTRATION) et de la methode (_detect_orchestrator_conflicts).
Usage unique : python TOOLS/AGENT_SUPERVISOR/tests/align_t429_tests_20261129.py
"""
from pathlib import Path

path = Path(__file__).resolve().parent / 'test_t429_regressions.py'
text = path.read_text(encoding='utf-8')
text = text.replace("assert 'SESSION DE COORDINATION' ", 'assert "SESSION D\'ORCHESTRATION" ')
text = text.replace('_detect_coordination_conflicts()', '_detect_orchestrator_conflicts()')
path.write_text(text, encoding='utf-8')
print('tests alignes (notice + nom de methode)')
