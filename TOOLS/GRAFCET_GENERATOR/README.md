# GRAFCET GENERATOR — Vue animée du cycle Auto de dragage

Page web autonome qui anime le GRAFCET du cycle semi-automatique (`CODE/G_CYCLE/FB_CycleSemiAuto.st`) :
synoptique de la machine, timeline des étapes AX, mode lecture démo.

## Utilisation

Double-clic sur `OPEN_CYCLE_AUTO.bat` : régénère la page à partir de `data_auto.json`, puis l'ouvre dans le navigateur.

| Fichier | Rôle |
|---|---|
| `OPEN_CYCLE_AUTO.bat` | Lanceur (génération + ouverture) |
| `generate_cycle_auto.py` | Injecte `data_auto.json` dans la page |
| `data_auto.json` | Étapes et transitions du cycle Auto |
| `cycle_auto_lumineux.html` | La page animée |

## Limites

- `data_auto.json` est maintenu à la main : il n'est pas extrait automatiquement du code. Vérifié le 2026-12-08 :
  les 22 identifiants d'étapes cités existent dans `FB_CycleSemiAuto.st`.
- Les anciennes vues Homing (`cycle_homing_*.html`, `index.html`, `data_homing.json` et leurs générateurs) ont été
  retirées le 2026-12-08 : 8 étapes sur 11 n'existaient plus après la refonte du homing du 2026-11-18
  (récupérables dans l'historique git, commit `26cde83c^`).
