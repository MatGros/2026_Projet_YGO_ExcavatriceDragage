"""R29/E2 (2026-11-29) : detection MECANIQUE du changement d'objectif.
Attendus du test aveugle et de la red team : A recadrage exploitant + motif = accepte, 0
sous-tache ; B agent sans motif sur >=2 champs = a_justifier + exactement 1 sous-tache
PROPOSEE ; C agent sans motif sur 1 champ sous seuil = a_justifier, 0 sous-tache ;
idempotence (rejouer A ne recree rien) ; ecritures du service exclues.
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

BASE = dict(primary_goal='Livrer la doc rev-a', criteria='G200 PASS', scope_permissions='DOC/')
E = 'Ligne preuve objectif.'


def _apply(svc, sid, structure, **fields):
    payload = dict(action='set_mission_structure', id=sid, structure=structure)
    payload.update(fields)
    return svc.command(payload)


def test_objectif_change_scenarios(tmp_path, monkeypatch):
    monkeypatch.setenv('WORKFLOW_TRACE_DIR', str(tmp_path / 'trace'))
    svc, _source, sid = service(tmp_path)
    try:
        session = svc.sessions[sid]
        _apply(svc, sid, BASE)

        # A — recadrage exploitant valide + motif : accepte, aucune sous-tache.
        new_a = dict(BASE, primary_goal='Livrer la doc rev-b')
        _apply(svc, sid, new_a, motif='GO exploitant 2026-11-29 revision b')
        entry_a = session['objective_history'][-1]
        assert entry_a['changed_fields'] == ['primary_goal'], entry_a
        assert entry_a['validation'] == 'accepte', entry_a
        assert 'sous_tache_proposee' not in entry_a
        assert not [a for a in session['alerts'] if a.get('category') == 'objectif_modifie']

        # B — agent, sans motif, 2 champs : a_justifier + 1 sous-tache proposee.
        new_b = dict(new_a, primary_goal='Refondre le protocole Modbus', scope_permissions='CODE/')
        _apply(svc, sid, new_b, by='agent')
        entry_b = session['objective_history'][-1]
        assert entry_b['changed_fields'] == ['primary_goal', 'scope_permissions'], entry_b
        assert entry_b['validation'] == 'a_justifier'
        assert 'sous_tache_proposee' in entry_b
        proposals = [e for e in session['events'] if e.get('kind') == 'sous_tache_proposee']
        assert len(proposals) == 1, 'exactement une proposition de sous-tache'
        alerts = [a for a in session['alerts'] if a.get('category') == 'objectif_modifie']
        assert len(alerts) == 1, 'un constat objectif_modifie pour la validation humaine'

        # C — agent, sans motif, 1 champ : a_justifier, 0 nouvelle sous-tache.
        new_c = dict(new_b, criteria='G200 PASS + revue')
        _apply(svc, sid, new_c, by='agent')
        entry_c = session['objective_history'][-1]
        assert entry_c['changed_fields'] == ['criteria']
        assert entry_c['validation'] == 'a_justifier'
        assert 'sous_tache_proposee' not in entry_c
        assert len([e for e in session['events'] if e.get('kind') == 'sous_tache_proposee']) == 1

        # Idempotence : rejouer la MEME ecriture ne cree ni evenement ni entree.
        before = len(session['objective_history'])
        _apply(svc, sid, new_c, by='agent')
        assert len(session['objective_history']) == before

        # Ecriture du SERVICE (origin=contrat, ex. socle client) : jamais comptee.
        _apply(svc, sid, dict(new_c, primary_goal='Socle auto'), origin='contrat')
        assert len(session['objective_history']) == before, 'les ecritures service/contrat sont exclues'
    finally:
        svc.close()
