"""E3 intégrité (revue E1-E4, 2026-11-29) : l'épinglage ne doit pas être circulaire.
Un agent qui modifie la fixture ET réécrit PINS.sha256 est REFUSÉ (racine de confiance en
dur dans le code) ; un fichier .py non épinglé ajouté dans le dossier est REFUSÉ aussi.
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'TOOLS/AGENT_SUPERVISOR/scripts'))

import claim_verification as cv  # noqa: E402


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_pins_reecrits_ne_suffisent_pas(tmp_path, monkeypatch):
    fixtures = tmp_path / 'fixtures'
    fixtures.mkdir()
    for name in ('ok_check.py', 'ko_check.py'):
        shutil.copy(cv.FIXTURES / name, fixtures / name)
    shutil.copy(cv.FIXTURES / 'pytest.ini', fixtures / 'pytest.ini')
    # L'attaquant modifie la fixture ET son fichier de pins.
    (fixtures / 'ok_check.py').write_text('def test_ok():\n    assert True\n', encoding='utf-8')
    (fixtures / 'PINS.sha256').write_text(_sha256(fixtures / 'ok_check.py') + '  ok_check.py\n',
                                          encoding='utf-8')
    monkeypatch.setattr(cv, 'FIXTURES', fixtures)
    result = cv.verify('E3-OK')
    assert result.get('refus') is True, result
    assert 'non epinglee ou modifiee' in result.get('reason', '')


def test_fichier_py_non_epingle_refuse(tmp_path, monkeypatch):
    fixtures = tmp_path / 'fixtures'
    fixtures.mkdir()
    for name in ('ok_check.py', 'ko_check.py', 'PINS.sha256', 'pytest.ini'):
        shutil.copy(cv.FIXTURES / name, fixtures / name)
    monkeypatch.setattr(cv, 'FIXTURES', fixtures)
    assert cv.verify('E3-OK').get('refus') is False
    (fixtures / 'conftest.py').write_text('import os\n', encoding='utf-8')
    result = cv.verify('E3-OK')
    assert result.get('refus') is True and 'non epingle' in result.get('reason', ''), result
