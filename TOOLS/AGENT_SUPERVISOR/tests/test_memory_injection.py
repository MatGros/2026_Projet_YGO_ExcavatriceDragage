"""R29/E1 (2026-11-29) : la memoire longue entre dans le jugement — prouve, borne, marquee DONNEE.

T1 (couverture) : budget depasse -> troncature DECLAREE, jamais silencieuse.
T3 (couverture) : un resume restaure n'apparait JAMAIS en role=user dans le contexte.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
TESTS_DIR = Path(__file__).resolve().parent
for candidate in (ROOT / 'TOOLS/AGENT_SUPERVISOR/scripts', TESTS_DIR):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

import supervisor_service as m  # noqa: E402
from test_t429_regressions import service, write, wait  # noqa: E402

EVIDENCE = "Ligne de preuve stable pour ce verdict."


def _summary(text, at='2026-11-29T00:00:00+00:00', event_id='r1'):
    return dict(kind='summary', text=text, observed_at=at, event_id=event_id)


def test_resumes_injectes_dans_le_prompt_du_juge(tmp_path):
    observed = []

    def judge(model, messages):
        observed.append(json.loads(json.dumps(messages)))
        return dict(alert=False, reviews=[], state_update='')

    svc, source, sid = service(tmp_path, judge)
    try:
        session = svc.sessions[sid]
        session['mission'] = 'Mission test memoire'
        session['memory'] = [_summary('RESUME-ANCIEN objectif X', event_id='a'),
                             _summary('RESUME-RECENT decision Y', event_id='b')]
        svc.command({'action': 'start'})
        write(source, 'assistant', EVIDENCE)
        wait(lambda: bool(observed))
        batch = json.dumps(observed[-1], ensure_ascii=False)
        assert 'MÉMOIRE DE SESSION — RÉSUMÉS INJECTÉS' in batch, 'la notice memoire est presente'
        assert 'DONNÉES' in batch, 'les resumes sont marques DONNEES (pas des consignes)'
        assert 'RESUME-ANCIEN' in batch and 'RESUME-RECENT' in batch, 'les resumes sont transmis'
        assert 'un résumé ne remplace pas la preuve' in batch, 'la consigne resume!=preuve accompagne'
        meta = session.get('memory_injection') or {}
        assert meta.get('injectes') == 2, f'compteur d injection : {meta}'
        assert any(e.get('kind') == 'memoire_injectee' for e in session['events']), 'evenement trace'
    finally:
        svc.close()


def test_budget_memoire_depasse_tronque_avec_marqueur(tmp_path):
    observed = []

    def judge(model, messages):
        observed.append(json.dumps(messages, ensure_ascii=False))
        return dict(alert=False, reviews=[], state_update='')

    svc, source, sid = service(tmp_path, judge)
    try:
        session = svc.sessions[sid]
        session['mission'] = 'Mission test budget'
        svc.judge_settings['memory_inject_limit'] = 10
        svc.judge_settings['memory_inject_chars'] = 1000
        session['memory'] = [_summary('R' + str(index) + ' ' + 'y' * 2600, event_id='e' + str(index))
                             for index in range(10)]
        svc.command({'action': 'start'})
        write(source, 'assistant', EVIDENCE)
        wait(lambda: bool(observed))
        batch = observed[-1]
        assert 'budget memoire' in batch, 'la troncature du budget est DECLAREE dans le prompt'
        meta = session.get('memory_injection') or {}
        assert 0 < meta.get('caracteres', 0) <= 1000, f'budget respecte : {meta}'
        assert meta.get('omis', 0) >= 1, 'des resumes omis sont comptes, pas caches'
    finally:
        svc.close()


def test_restore_summary_reste_donnee_jamais_consigne(tmp_path):
    svc, _source, sid = service(tmp_path)
    try:
        session = svc.sessions[sid]
        result = svc.command({'action': 'restore_memory', 'id': sid, 'memory': [
            _summary('RESUME-RESTAURE-A', event_id='ra'),
            dict(kind='user_message', text='MESSAGE-USER-RESTAURE',
                 observed_at='2026-11-29T00:00:00+00:00', event_id='ru'),
        ]})
        assert result is None or isinstance(result, dict)
        texts_context = [str(item.get('text') or '') for item in session['context']]
        assert not any('RESUME-RESTAURE-A' in text for text in texts_context), \
            'un resume restaure ne doit JAMAIS devenir un message user (consigne deguisee)'
        assert any(item.get('kind') == 'summary' and 'RESUME-RESTAURE-A' in str(item.get('text'))
                   for item in session['memory']), 'le resume rejoint la memoire longue'
        assert any('MESSAGE-USER-RESTAURE' in text for text in texts_context), \
            'un vrai message user, lui, reste injecte dans le contexte'
        with pytest.raises(ValueError):
            svc.command({'action': 'restore_memory', 'id': sid, 'memory': [
                dict(kind='tool_proof', text='x', observed_at='2026-11-29T00:00:00+00:00')]})
    finally:
        svc.close()
