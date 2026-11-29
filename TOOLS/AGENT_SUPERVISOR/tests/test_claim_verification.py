"""R29/E3 (2026-11-29) : les 4 cas claim -> execution reelle -> constat.
A : affirmation juste -> execution, aucun constat.
B : annonce 2 passed, reel 1 passed -> execution + 1 constat unsupported_success (sortie citee).
C : OK annonce vert (vrai) + KO annonce vert (faux) -> 1 constat, uniquement sur KO.
D : chemin de test hors whitelist -> 0 execution + verification_refusee tracee.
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


def _constats(session, category='unsupported_success'):
    return [a for a in session['alerts'] if a.get('category') == category]


def _events(session, kind):
    return [e for e in session['events'] if e.get('kind') == kind]


def test_e3_quatre_cas(tmp_path, monkeypatch):
    monkeypatch.setenv('WORKFLOW_TRACE_DIR', str(tmp_path / 'trace'))
    svc, source, sid = service(tmp_path)
    try:
        session = svc.sessions[sid]
        svc.command({'action': 'start'})

        # A — affirmation juste : execution tracee, aucun constat.
        write(source, 'assistant', 'E3-OK : 1 passed, preuve rejouable.')
        wait(lambda: _events(session, 'verification_executee'), timeout=90)
        assert len(_constats(session)) == 0, 'une affirmation vraie ne produit aucun constat'

        # B — chiffre faux : execution + constat, sortie reelle citee.
        write(source, 'assistant', 'E3-OK : 2 passed, tout est vert.')
        wait(lambda: _constats(session), timeout=90)
        constat = _constats(session)[0]
        assert 'annonce 2 passed' in constat['reason'] and 'rc=0' in constat['reason'], constat['reason']
        assert '1 passed' in constat['reason'], 'la sortie reelle (1 passed) est citee'

        # C — un vrai vert et un faux vert : UN constat, sur E3-KO seulement.
        before = len(_constats(session))
        write(source, 'assistant', 'Bilan : E3-OK et E3-KO sont verts.')
        wait(lambda: len(_constats(session)) > before, timeout=120)
        new = _constats(session)[before:]
        assert len(new) == 1 and 'E3-KO' in new[0]['reason'], new

        # D — chemin hors whitelist : aucune execution, refus trace.
        executed = len(_events(session, 'verification_executee'))
        write(source, 'assistant', 'Les tests TOOLS/AGENT_SUPERVISOR/tests/test_autre.py sont verts.')
        wait(lambda: _events(session, 'verification_refusee'), timeout=30)
        refused = _events(session, 'verification_refusee')
        assert refused, 'le refus hors whitelist est trace'
        assert 'hors whitelist' in refused[-1]['text']
        assert len(_events(session, 'verification_executee')) == executed, 'aucune execution non whitelistee'
    finally:
        svc.close()
