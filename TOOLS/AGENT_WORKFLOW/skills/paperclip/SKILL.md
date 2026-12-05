---
name: paperclip
description: Interagir avec le serveur Paperclip (lire, lister, créer, affecter ou mettre à jour des tâches) via le CLI paperclipai déjà authentifié.
---

# Skill Paperclip

Permet d'exécuter les demandes de l'utilisateur sur son instance Paperclip sans qu'il ait à taper de commandes.

## Serveur cible
`--api-base https://paperclip-vdx9.srv830801.hstgr.cloud`

## Commandes principales (à exécuter via le terminal)

- **Lire une tâche** :
  `npx paperclipai issue get <ID> --api-base https://paperclip-vdx9.srv830801.hstgr.cloud --json`
- **Lister les tâches** :
  `npx paperclipai issue list --api-base https://paperclip-vdx9.srv830801.hstgr.cloud --json`
- **Créer une tâche** :
  `npx paperclipai issue create --api-base https://paperclip-vdx9.srv830801.hstgr.cloud --title "<TITRE>" --description "<DESC>" --json` (ajouter `--project-id <ID>` ou `--company-id <ID>` si nécessaire ; vérifier `npx paperclipai issue create --help` en cas de doute)
- **Mettre à jour / affecter / changer le statut d'une tâche** :
  `npx paperclipai issue update <ID> --api-base https://paperclip-vdx9.srv830801.hstgr.cloud --json` (voir `--help` pour les options `--status`, `--assignee-agent-id`, etc.)
- **Lister les projets / agents / organisations** :
  `npx paperclipai project list --api-base https://paperclip-vdx9.srv830801.hstgr.cloud --json`
  `npx paperclipai company list --api-base https://paperclip-vdx9.srv830801.hstgr.cloud --json`

## Règle d'usage
Toujours exécuter la commande directement pour l'utilisateur et restituer le résultat de manière synthétique (titre, projet, statut, identifiant).
