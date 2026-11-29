# T429 — Poses humaines restantes (2026-11-29)

> État : E0–E4 exécutés et committés (`e0a56349` → `42400f74`). Ce qui suit ne peut pas être
> fait par un agent seul — chaque ligne dit **qui**, **quoi**, et **la preuve attendue**.

## 1. Validations (règle 10 — l'agent ne valide jamais son travail)

- **Visa E0–E4** par l'exploitant : lire `PREUVES/20261129_E0_BASELINE/` (76→86 passed, DOM,
  layout, plugin) et le diff des commits. Sans visa, aucune clôture.
- **Revue externe E1–E4** : lancée le 2026-11-29 (agent en lecture seule) ; résultats à intégrer
  avant visa.

## 2. Poses techniques bloquées côté humain

- **M17 étape 3** — constat `scope_drift` citable par le Superviseur : la commande `task_scope`
  exige une dérogation auto-mode (refusée automatiquement). GO déjà tracé
  (`GO_T429_20261115_ecriture-volontaire.md`). Action : accorder la dérogation OU fournir le
  constat à la main avec la sortie brute.
- **M11** — décision de nommage de la famille d'acteur MMX : appartient au lot `T000_SESSION_NAMING`
  (autre session). Tant qu'elle n'est pas tranchée, ne rien renommer.
- **M21** — liste de référence des modèles : enrichir `DOC/.../MODEL_ROUTING.md` (documentation =
  hors périmètre T429). Le service lira une liste en configuration, jamais le dépôt.

## 3. Accord explicite requis

- **M13 — push** : les commits locaux ne partent jamais sans un « tu peux push » de l'exploitant,
  après relecture du `git diff` réel. (Hook `pre-push` en rappel.)
- **Deny-list** (hooks/skills/réglages) : toute modification exige la phrase exacte du hook.
- **AC-F3.5 / AC-F3.9** : observation en conditions réelles par l'exploitant (constats humains).

## 4. Après un redémarrage du service

- Les sessions repartent **en pause de sécurité** (comportement voulu). Un clic « Reprendre »
  par session est nécessaire ; c'est aussi ce qui permettra de voir en live l'injection mémoire
  (résumés, compteurs « Injectés au juge ») et le bandeau migration s'il y a lieu.
