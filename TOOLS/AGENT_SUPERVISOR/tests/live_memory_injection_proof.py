"""Preuve live E1 (2026-11-29) : attend qu'un tour de juge ait injecte la memoire longue
et affiche le premier constat. Lecture seule (GET API). Borne : 60 x 2 s.
"""
import json
import time
import urllib.request

BASE = 'http://127.0.0.1:8082/api/supervision'


def snapshot():
    with urllib.request.urlopen(BASE, timeout=8) as response:
        return json.load(response)


def main():
    for attempt in range(60):
        try:
            data = snapshot()
        except Exception as exc:
            time.sleep(2)
            continue
        hits = [(s.get('alias'), (s.get('memory_state') or {}).get('resumes_injectes'),
                 (s.get('memory_state') or {}).get('caracteres_injectes'),
                 (s.get('memory_state') or {}).get('resumes_omis'))
                for s in data.get('sessions') or []
                if (s.get('memory_state') or {}).get('resumes_injectes')]
        if hits:
            print('PREUVE LIVE injection (alias, resumes, caracteres, omis) :')
            for row in hits:
                print(' ', row)
            return 0
        time.sleep(2)
    print('AUCUN tour de juge avec injection en 120 s (sessions au repos) — preuve portee par les tests stubs')
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
