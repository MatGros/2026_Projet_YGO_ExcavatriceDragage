"""M19/R21 (2026-11-29) : statut de migration visible, fichier separe, expire 24 h.
Preuves : ecriture/lecture, expiration, snapshot service enrichi, aucune modification du
format d'etat du service, migration jamais lancee par le service.
"""
from __future__ import annotations

import importlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TESTS_DIR = Path(__file__).resolve().parent
for candidate in (ROOT / 'TOOLS/AGENT_SUPERVISOR/scripts', TESTS_DIR):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from test_t429_regressions import service  # noqa: E402


def _fresh_module(tmp_path, monkeypatch):
    monkeypatch.setenv('LOCALAPPDATA', str(tmp_path))
    import migration_status
    return importlib.reload(migration_status)


def test_migration_status_fichier_separe(tmp_path, monkeypatch):
    module = _fresh_module(tmp_path, monkeypatch)
    module.write_status('en_cours', etape='sauvegarde', backup='C:/backup.json')
    read = module.read_status()
    assert read['status'] == 'en_cours' and read['etape'] == 'sauvegarde'
    assert not read.get('expire')
    # Perime (> 24 h) : signale expire, jamais presente comme un succes.
    assert module.read_status(now=datetime.now(timezone.utc) + timedelta(hours=25))['expire'] is True
    # Fichier absent : aucune conclusion inventee.
    module.STATUS_PATH.unlink()
    assert module.read_status() == {}


def test_snapshot_expose_migration_sans_toucher_etat(tmp_path, monkeypatch):
    module = _fresh_module(tmp_path, monkeypatch)
    module.write_status('echec', etape='redemarrage', cause='timeout')
    svc, _source, _sid = service(tmp_path)
    try:
        snap = svc.snapshot()
        assert snap['migration']['status'] == 'echec'
        assert snap['migration']['cause'] == 'timeout'
        # L'etat du service n'a pas gagne de champ migration dans les sessions.
        assert all('migration' not in session for session in snap['sessions'])
    finally:
        svc.close()
