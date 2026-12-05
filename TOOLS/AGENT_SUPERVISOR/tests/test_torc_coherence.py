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


# --- TORC hors catalogue (decision exploitant 2026-12-05) -------------------------------------
import pytest  # noqa: E402

_CATALOG = 'tasks:\n  - id: T429\n    statut: "⏳"\n    titre: "x"\n'


def _cats(session):
    return {a.get('category') for a in session['alerts']}


def _run(tmp_path, monkeypatch, task_ref, mission='Orchestrer', turns=0, catalog_present=True):
    catalog = tmp_path / 'TASKS.yaml'
    if catalog_present:
        catalog.write_text(_CATALOG, encoding='utf-8')
    monkeypatch.setenv('T429_TASKS_CATALOG', str(catalog))
    monkeypatch.setenv('WORKFLOW_TRACE_DIR', str(tmp_path / 'trace'))
    svc, _source, sid = service(tmp_path)
    try:
        session = svc.sessions[sid]
        session['alias'] = 'TORC-CC10'
        session['mission'] = mission
        session['mission_structure'] = dict(primary_goal='x', criteria='y', scope_permissions='z',
                                            task_ref=task_ref)
        session['judge_turn_count'] = turns
        session['session_journal'] = []
        svc._detect_torc_coherence(session)
        return _cats(session)
    finally:
        svc.close()


@pytest.mark.parametrize('ref', ['TORC', 'TORC-CC10', 'torc'])
def test_c1_torc_hors_catalogue(tmp_path, monkeypatch, ref):
    cats = _run(tmp_path, monkeypatch, ref)
    assert 'tache_inconnue_catalogue' not in cats
    assert 'orchestrateur_sans_tache' not in cats


@pytest.mark.parametrize('ref', ['T999', 'TORCX'])
def test_c2_tache_inconnue_signalee(tmp_path, monkeypatch, ref):
    assert 'tache_inconnue_catalogue' in _run(tmp_path, monkeypatch, ref)


@pytest.mark.parametrize('ref', ['', 'N/A', '-'])
def test_c3_sans_tache(tmp_path, monkeypatch, ref):
    assert 'orchestrateur_sans_tache' in _run(tmp_path, monkeypatch, ref)


def test_c4_sans_objectif(tmp_path, monkeypatch):
    cats = _run(tmp_path, monkeypatch, 'TORC', mission='')
    assert 'orchestrateur_sans_objectif' in cats
    assert 'tache_inconnue_catalogue' not in cats


def test_c5_sans_production_torc(tmp_path, monkeypatch):
    assert 'orchestrateur_sans_production' in _run(tmp_path, monkeypatch, 'TORC', turns=8)


def test_c6_torc_suffixe_libre_hors_catalogue(tmp_path, monkeypatch):
    assert 'tache_inconnue_catalogue' not in _run(tmp_path, monkeypatch, 'TORC-FOO')


def test_c7_catalogue_absent_torc(tmp_path, monkeypatch):
    cats = _run(tmp_path, monkeypatch, 'TORC', catalog_present=False)
    assert 'tache_inconnue_catalogue' not in cats


def test_c7_catalogue_absent_tache_inconnue(tmp_path, monkeypatch):
    # Comportement actuel fige (pas corrige) : catalogue absent + T999 -> alerte presente.
    cats = _run(tmp_path, monkeypatch, 'T999', catalog_present=False)
    assert 'tache_inconnue_catalogue' in cats


def test_c8_tache_presente_au_catalogue(tmp_path, monkeypatch):
    assert 'tache_inconnue_catalogue' not in _run(tmp_path, monkeypatch, 'T429')
