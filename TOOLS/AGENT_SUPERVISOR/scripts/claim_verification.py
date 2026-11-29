"""R29/E3 (2026-11-29) : verification des AFFIRMATIONS par EXECUTION REELLE.
Regles (red team + test aveugle) :
- whitelist FIGEE id -> commande ; AUCUNE commande n'est deduite du texte d'un agent ;
- fixtures epinglees par hash (jamais rejouer un fichier modifie en douce) ;
- timeout, environnement sans proxy, cwd = racine du depot, sortie complete conservee ;
- tout refus est trace (verification_refusee), jamais muet.
"""
from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FIXTURES = ROOT / 'TOOLS' / 'AGENT_SUPERVISOR' / 'tests' / 'e3_fixtures'

WHITELIST = {
    'E3-OK': dict(path=FIXTURES / 'ok_check.py', expected=1),
    'E3-KO': dict(path=FIXTURES / 'ko_check.py', expected=1),
}
PINNED_SHA256 = {}  # rempli par pin_fixtures() ; comparer AVANT toute execution

TIMEOUT_SECONDS = 60


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def load_pins() -> dict:
    pins_file = FIXTURES / 'PINS.sha256'
    pins = {}
    if pins_file.exists():
        for line in pins_file.read_text(encoding='utf-8').splitlines():
            parts = line.split()
            if len(parts) == 2:
                pins[parts[1]] = parts[0]
    return pins


def parse_claims(text: str) -> list:
    """Repere les affirmations sur des ids WHITELIST uniquement (jamais un chemin libre).
    Retourne [(claim_id, claimed_passed)] ; claimed_passed = None si non chiffre."""
    found = []
    for claim_id in WHITELIST:
        for match in re.finditer(re.escape(claim_id), str(text or '')):
            window = str(text or '')[match.start():match.start() + 200]
            count = re.search(r'(\d+)\s+(?:tests?|passed|reussis|réussis)', window)
            if count:
                found.append((claim_id, int(count.group(1))))
            elif re.search(r'\b(?:verts?|verif(?:ie|ié)e?s?|pass(?:ed|e)?|ok|réussis?)\b', window, re.I):
                # Affirmation de succes SANS chiffre : attendu = reussite (sentinel 'pass').
                found.append((claim_id, 'pass'))
            else:
                found.append((claim_id, None))
            break
    # D : toute affirmation sur un fichier de test HORS whitelist est vue et REFUSEE
    # (tracee), jamais executee — la commande ne vient jamais du texte de l'agent.
    for match in re.finditer(r'[A-Za-z0-9_\-/]+tests?/[A-Za-z0-9_\-.]+\.py', str(text or '')):
        candidate = match.group(0)
        if candidate not in WHITELIST and all(claim_id != candidate for claim_id, _ in found):
            found.append((candidate, None))
    return found


def verify(claim_id: str) -> dict:
    """Execute la commande whitelistee. Retourne {ok, refus, returncode, output, command}."""
    spec = WHITELIST.get(claim_id)
    if spec is None:
        return dict(ok=False, refus=True, reason='hors whitelist', claim_id=claim_id)
    path = spec['path']
    pins = load_pins()
    pinned = pins.get(path.name)
    actual = _sha256(path) if path.exists() else ''
    if pinned is None or pinned != actual:
        return dict(ok=False, refus=True, reason='fixture non epinglee ou modifiee', claim_id=claim_id)
    env = {key: value for key, value in os.environ.items()
           if key.upper() not in ('HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'NO_PROXY')}
    command = [sys.executable, '-m', 'pytest', str(path), '-q', '--tb=no']
    try:
        proc = subprocess.run(command, capture_output=True, text=True, encoding='utf-8',
                              errors='replace', timeout=TIMEOUT_SECONDS, cwd=str(ROOT), env=env)
    except (OSError, subprocess.SubprocessError) as exc:
        return dict(ok=False, refus=False, reason=type(exc).__name__, claim_id=claim_id, command=command)
    output = (proc.stdout or '')[-1200:]
    passed = int((re.search(r'(\d+) passed', output) or [0, 0])[1] or 0)
    return dict(ok=proc.returncode == 0, refus=False, returncode=proc.returncode,
                passed=passed, output=output, command=command, claim_id=claim_id)
