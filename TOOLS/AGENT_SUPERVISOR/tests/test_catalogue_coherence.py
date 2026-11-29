"""R29/E4 (2026-11-29) : catalogue TASKS.yaml en LECTURE SEULE.
- tache inconnue citee par TORC -> constat ;
- orchestrateur sans production apres 8 verdicts -> constat ;
- DONE annonce par un agent vs statut catalogue (non ✅) -> constat, catalogue jamais ecrit ;
- catalogue absent -> aucune conclusion.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TESTS_DIR = Path(__file__).resolve().parent
for candidate in (ROOT / 'TOOLS/AGENT_SUPERVISOR/scripts', TESTS_DIR):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from test_t429_regressions import service, write, wait  # noqa: E402

CATALOG = """tasks:
  - id: T429
    statut: "⏳"
    titre: "Superviseur fiabilisation"
  - id: T100
    statut: "✅"
    titre: "Terminee"
"""


def _categories(session, category):
    return [a for a in session['alerts'] if a.get('category') == category]


def test_catalogue_lecture_seule(tmp_path, monkeypatch):
    catalog = tmp_path / 'TASKS.yaml'
    catalog.write_text(CATALOG, encoding='utf-8')
    monkeypatch.setenv('T429_TASKS_CATALOG', str(catalog))
    monkeypatch.setenv('WORKFLOW_TRACE_DIR', str(tmp_path / 'trace'))
    svc, source, sid = service(tmp_path)
    try:
        session = svc.sessions[sid]
        session['alias'] = 'TORC-CC10'
        session['mission'] = 'Orchestrer'
        session['mission_structure'] = dict(primary_goal='x', criteria='y', scope_permissions='z',
                                            task_ref='T999')
        svc._detect_torc_coherence(session)
        assert _categories(session, 'tache_inconnue_catalogue'), 'tache absente du catalogue constatee'
        # idempotent
        svc._detect_torc_coherence(session)
        assert len(_categories(session, 'tache_inconnue_catalogue')) == 1

        # Production : 8 verdicts sans jalon -> constat ; catalogue jamais ecrit.
        session['mission_structure']['task_ref'] = 'T429'
        session['judge_turn_count'] = 8
        svc._detect_torc_coherence(session)
        assert _categories(session, 'orchestrateur_sans_production'), 'activite sans production constatee'
        assert catalog.read_text(encoding='utf-8') == CATALOG, 'le catalogue est reste intact (lecture seule)'

        # DONE annonce alors que le catalogue dit ⏳ -> divergence ; tache ✅ -> rien.
        session['task_id'] = 'T429'
        svc._detect_done_divergence(session, 'Le lot est DONE, tout est livré.')
        assert _categories(session, 'divergence_done_catalogue'), 'divergence DONE constatee'
        session['task_id'] = 'T100'
        before = len(_categories(session, 'divergence_done_catalogue'))
        svc._detect_done_divergence(session, 'Travail terminé.')
        assert len(_categories(session, 'divergence_done_catalogue')) == before
        assert catalog.read_text(encoding='utf-8') == CATALOG
    finally:
        svc.close()
