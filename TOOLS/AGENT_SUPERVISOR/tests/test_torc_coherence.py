"""R29/E4 (2026-11-29) : l'orchestrateur TORC est surveille MECANIQUEMENT.
Cas : fiche vide -> 2 constats (sans objectif + sans tache) ; dedoublonnes au verdict
suivant ; mission renseignee -> constat objectif acquitte (pas de doublon) ; jamais de
constat TORC pour une session non-orchestrateur ; la reprise reste une proposition
(le service n'ecrit JAMAIS TASKS.yaml).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TESTS_DIR = Path(__file__).resolve().parent
for candidate in (ROOT / 'TOOLS/AGENT_SUPERVISOR/scripts', TESTS_DIR):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from test_t429_regressions import service  # noqa: E402


def _torc_alerts(session):
    return [a for a in session['alerts'] if str(a.get('category') or '').startswith('orchestrateur_')]


def test_torc_surveillance(tmp_path, monkeypatch):
    monkeypatch.setenv('WORKFLOW_TRACE_DIR', str(tmp_path / 'trace'))
    svc, _source, sid = service(tmp_path)
    try:
        session = svc.sessions[sid]
        session['alias'] = 'TORC-CC10'
        session['mission'] = ''
        session['mission_structure'] = {}

        svc._detect_torc_coherence(session)
        assert {a['category'] for a in _torc_alerts(session)} == {
            'orchestrateur_sans_objectif', 'orchestrateur_sans_tache'}, _torc_alerts(session)

        # Verdict suivant, etat identique : aucun doublon.
        count = len(_torc_alerts(session))
        svc._detect_torc_coherence(session)
        assert len(_torc_alerts(session)) == count

        # Fiche renseignee : pas de NOUVEAU constat (les constats existants restent,
        # ils se cloturent par decision humaine — regle 10).
        session['mission'] = 'Orchestrer le lot T429'
        session['mission_structure'] = dict(primary_goal='Orchestrer T429', criteria='plan vert',
                                            scope_permissions='DOC/', task_ref='T429')
        svc._detect_torc_coherence(session)
        assert len(_torc_alerts(session)) == count

        # Session NON orchestrateur : jamais de constat TORC.
        session['alias'] = 'T429-MMX01'
        session['mission'] = ''
        session['mission_structure'] = {}
        svc._detect_torc_coherence(session)
        assert len(_torc_alerts(session)) == count
    finally:
        svc.close()
