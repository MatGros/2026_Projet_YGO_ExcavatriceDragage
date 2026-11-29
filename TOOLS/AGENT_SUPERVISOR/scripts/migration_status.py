"""M19/R21 (R29, 2026-11-29) : statut de migration VISIBLE sans toucher au format d'etat.
Fichier dedie migration_status.json sous LOCALAPPDATA/ExcavatriceDragage ; ecrit par le
script de migration (une etape a la fois), lu en LECTURE SEULE par le service et l'IHM.
Statut perime au-dela de 24 h : affiche comme expire, jamais comme un succes.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

STATUS_PATH = Path(os.environ.get('LOCALAPPDATA', str(Path.home() / '.local/share'))) \
    / 'ExcavatriceDragage' / 'migration_status.json'
FRESH_FOR = timedelta(hours=24)
STATES = ('en_cours', 'reussie', 'echec')


def write_status(status: str, etape: str = "", cause: str = "", backup: str = "") -> Path:
    """Appele par le script de migration ; jamais par le service."""
    STATUS_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = dict(status=status, etape=etape, cause=cause, backup=backup,
                   at=datetime.now(timezone.utc).isoformat())
    STATUS_PATH.write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
    return STATUS_PATH


def read_status(now=None) -> dict:
    """Lecture seule ; fichier absent/illisible -> {} (aucune conclusion inventee)."""
    try:
        payload = json.loads(STATUS_PATH.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    if not isinstance(payload, dict) or payload.get('status') not in STATES:
        return {}
    try:
        stamp = datetime.fromisoformat(str(payload.get('at')))
    except ValueError:
        stamp = None
    if stamp is not None:
        if stamp.tzinfo is None:
            stamp = stamp.replace(tzinfo=timezone.utc)
        if (now or datetime.now(timezone.utc)) - stamp > FRESH_FOR:
            return dict(payload, expire=True)
    return payload
