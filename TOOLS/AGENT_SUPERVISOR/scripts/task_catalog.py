"""R29/E4 (2026-11-29) : lecture LECTURE SEULE du catalogue TASKS.yaml.
Le service ne l'ecrit jamais, ne le corrige jamais : il CONSTATE une divergence entre ce
qu'un agent annonce (DONE) et l'etat reel du catalogue, ou une tache inconnue.
Cache par (chemin, mtime, taille) ; YAML absent/illisible -> aucune conclusion (jamais devine).
"""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CATALOG = ROOT / 'DOC' / 'WFLOW' / 'TASKS.yaml'
DONE_MARKS = {'✅'}  # ✅ uniquement : ❌ = abandonnee, ⏳ = en cours, ⏸️ = pause

_CACHE = dict(signature=None, entries={})


def catalog_path() -> Path:
    override = os.environ.get('T429_TASKS_CATALOG')
    return Path(override) if override else DEFAULT_CATALOG


def _load():
    path = catalog_path()
    try:
        stat = path.stat()
        signature = (str(path), stat.st_mtime_ns, stat.st_size)
    except OSError:
        return {}
    if _CACHE['signature'] == signature:
        return _CACHE['entries']
    entries = {}
    try:
        import yaml
        data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
        tasks = data.get('tasks') if isinstance(data, dict) else data
        for task in tasks or []:
            if isinstance(task, dict) and task.get('id'):
                entries[str(task['id'])] = dict(statut=str(task.get('statut') or ''),
                                                titre=str(task.get('titre') or ''))
    except Exception:
        entries = {}
    _CACHE['signature'] = signature
    _CACHE['entries'] = entries
    return entries


def status_of(task_id: str):
    return _load().get(str(task_id or '').strip())


def is_done(status: str) -> bool:
    return str(status or '').strip() in DONE_MARKS
