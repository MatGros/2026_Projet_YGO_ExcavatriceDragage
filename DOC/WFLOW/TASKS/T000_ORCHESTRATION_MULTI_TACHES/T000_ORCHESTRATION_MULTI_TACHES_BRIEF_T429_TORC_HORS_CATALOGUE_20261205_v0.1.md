→ RELAIS : session T429 (T429-MMX01), verrou T429, continuation du chantier Superviseur.

# Brief T429 — le Superviseur doit accepter l'orchestrateur TORC hors catalogue (05/12/2026)

Émetteur : TORC-CC10 (orchestrateur). Destinataire : agent de T429. Transmis par l'exploitant.
Étude et lecture seule d'abord ; rien n'est écrit ni lancé avant validation de l'exploitant, puis implémentation.
Préambule de délégation : `TOOLS/AGENT_WORKFLOW/prompts/subagent_preamble.md`.

## Ta responsabilité
- Tu es garant du code, des tests et de la restitution de ce lot. Tu signales tout écart entre ce brief et le code réel observé.
- Pose une question plutôt qu'approximer. La lecture de tout le dépôt est autorisée ; seule l'écriture est limitée au périmètre ci-dessous.
- Tu ne commites pas : accord humain explicite, séparé du GO de code.

## OBJECTIF
Supprimer le faux constat `744f518c` (« Orchestrateur TORC rattaché à TORC, tâche ABSENTE du catalogue »).
`connect_session.py` (lignes 203-228) pose `task_ref = TORC` et décrit l'orchestrateur comme « hors catalogue, sans contrat par conception ».
`supervisor_service.py` (lignes 3131-3158) alerte pourtant `tache_inconnue_catalogue` parce que `task_catalog.status_of("TORC")` est vide.
Décision de l'exploitant (05/12) : TORC reste hors catalogue. Le défaut est dans le service.

## PÉRIMÈTRE / INTERDITS
- Autorisé : `TOOLS/AGENT_SUPERVISOR/scripts/supervisor_service.py` (contrôles d'un orchestrateur) et son test dédié (`TOOLS/AGENT_SUPERVISOR/tests/test_torc_coherence.py` ou un nouveau fichier de test ciblé).
- Interdit : `TASKS.yaml`, `CODE/`, `connect_session.py` (comportement), tout fichier de garde, tout autre chantier. Aucun nettoyage ni correction opportuniste. Signaler ≠ corriger.
- Interdit de clore un constat dans le Superviseur : la clôture de `744f518c` revient à l'exploitant.

## PHASES ET POINTS D'ARRÊT
1. Étude en lecture seule : relire les lignes 881-890 et 3121-3158 de `supervisor_service.py`, `connect_session.py` 203-228, `task_catalog.status_of`. Rendre un plan court. Arrêt : validation de l'exploitant.
2. Implémentation après GO : une exception explicite pour un `task_ref` d'orchestrateur hors catalogue (`TORC`, `TORC-*`), sans affaiblir les autres contrôles.
3. Revue indépendante du diff par un autre agent, puis tests ciblés.

## CRITÈRES TESTABLES
- C1 : session alias `TORC-CC10`, `task_ref = TORC`, mission non vide : aucune alerte `tache_inconnue_catalogue` ni `orchestrateur_sans_tache`.
- C2 : `task_ref` inconnu (ex. `T999`) : l'alerte `tache_inconnue_catalogue` reste.
- C3 : `task_ref` vide, `N/A` ou `-` : l'alerte `orchestrateur_sans_tache` reste.
- C4 : mission vide : `orchestrateur_sans_objectif` reste.
- C5 : suite `test_torc_coherence.py` verte (fichier ciblé, port isolé, jamais 8081 ni 8082 : `-x --tb=short`).

## CONSTATS ANNEXES (étude TORC du 05/12, à confirmer par toi avant de les traiter ; hors lot par défaut)
- Le test « 8 verdicts sans jalon » (`orchestrateur_sans_production`) est dans la branche `else` du `task_ref` valide : il est désactivé quand `task_ref` est vide.
- Un seul titre d'alerte couvre `tache_inconnue_catalogue` et `orchestrateur_sans_production` (« Orchestrateur sans tache ») : l'exploitant ne les distingue pas à l'affichage.
- `is_orchestrator_session` accepte tout alias qui commence par `TORC` et ne contrôle ni la plateforme ni l'unicité.

## SOUS-AGENTS AUTORISÉS
Challengers et reviewers en lecture seule, contexte frais ; un seul écrivain dans le périmètre.

## CHANTIERS CONCURRENTS (ne pas y écrire)
Sessions actives : T417-C (AGY02), T432 (CDX02), T430 (CDX04), T377 (CC03), T427 (CC02), T428 (DSH10). Recouvrement de fichiers non vérifié : lire `DOC/WFLOW/TASK_LOCKS.json` avant d'écrire.

## PREUVES ATTENDUES
`git diff` réel, sortie brute du test ciblé avec code retour, identifiant du commit de base.

## FORMAT DE RESTITUTION
Verdict court ; fichiers touchés ; critères C1 à C5 un par un ; tests ; risques résiduels ; hors scope constaté.
