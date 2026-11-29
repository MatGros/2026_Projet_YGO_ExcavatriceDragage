"""M12/R29 (2026-11-29) : la file d'ecoute du service est celle mesuree (128, cause racine
du faux « Offline » quand elle valait 5). Reglage unique, jamais duplique.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'TOOLS/AGENT_SUPERVISOR/scripts'))

import supervisor_server  # noqa: E402


def test_request_queue_size():
    assert supervisor_server.REQUEST_QUEUE_SIZE == 128
    source = Path(supervisor_server.__file__).read_text(encoding='utf-8')
    assert "'request_queue_size': REQUEST_QUEUE_SIZE" in source, \
        'la classe serveur utilise le reglage unique'
