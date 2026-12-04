# YGO — Plan de suivi M3 / bypass AU

**Mis à jour le 4 décembre 2026**

## Objectif

Préparer une **mise à jour limitée pour retirer le bypass AU**, en supprimant le faux défaut M3 sur butée et en conservant les protections contre les défauts réels.

Machine déjà livrée. Intervention sur site courte. Pour l’instant, nous travaillons avec **les traces et la simulation**.

## Où on en est

- **Fait** — inventaire des traces des 17–18 novembre, committé sur `main`.
- **Fait** — essai de simulation rapporté par Mathieu.
- **Prochaine action** — choisir deux ou trois extraits réels et décrire ce qui s’y passe.

## Ce qu’on sait

**Réel, selon Mathieu** — arrêt correct en manuel. En automatique, joystick maintenu plus de 1,5 s sur butée, défaut puis coupure AU indirecte. Bypass encore actif sur site.

**Simulation, essai du 3 décembre** — boutons IHM du joystick maintenus plus de dix secondes après les arrivées du cycle, sans défaut. Mathieu indique avoir retiré les bypass pour cet essai.

**À préciser quand l’information sera disponible** — version simulée, bypass exacts, étape d’arrivée et position de retour appelée « PM ».

## Jalons et points d’arrêt

**Statut actuel — J1 à engager.** Les tests, revues et challenges ci-dessous restent à réaliser.

### J1 — Extraits réels sélectionnés

**Travail** — choisir deux ou trois fenêtres, notamment Suivi_99, les deux Suivi_100, Suivi_101 vers 80–86 s et Suivi_102 vers 302–310 s. Relever mode, version connue, bypass disponibles et signaux utiles.

**Preuve / revue** — une fiche par extrait avec timestamps et sources. Vérifier les noms de canaux, le pas d’acquisition et les données manquantes.

**Point d’arrêt** — faire relire la sélection avant la comparaison. Les incertitudes de contexte sont explicites.

### J2 — Enchaînement réel reconstitué

**Travail** — dater le geste, les demandes, l’arrivée capteur, l’arrêt, le premier défaut et les réactions suivantes.

**Preuve / challenge** — une chronologie appuyée sur les signaux. Un autre lecteur vérifie si une autre interprétation reste compatible avec les mêmes données.

**Point d’arrêt** — décider quelles conclusions sont confirmées, réfutées ou indéterminées. Une donnée absente limite la conclusion et oriente la suite.

### J3 — Écart de simulation expliqué

**Travail en parallèle** — agent A sur joystick / cycle / demandes M3 ; agent B sur variateur / fréquence / frein / mot d’état. Les deux utilisent les mêmes extraits de référence.

**Test** — proposer puis réaliser un essai ciblé qui départage les hypothèses, avec version et réglages identifiés.

**Revue / challenge** — vérifier la fidélité des modèles et chercher une explication concurrente. Le défaut doit résulter du fonctionnement des équipements simulés.

**Point d’arrêt** — retenir les écarts démontrés et le périmètre du correctif avec Mathieu avant de modifier le programme machine.

### J4 — Correctif limité vérifié au banc

**Travail** — préparer un patch ciblé et comparer avant / après.

**Tests** — arrêts manuel et automatique, maintien sur butée, relâchement, départ inverse et mouvement anormal persistant. Vérifier séparément le maintien de la coupure AU et le réarmement.

**Revue / challenge** — relire le diff, les résultats et les cas de défaillance. Faire vérifier les impacts sur le manuel et les protections.

**Point d’arrêt** — Mathieu décide si le lot est prêt à être préparé pour le site. Les limites de la simulation restent consignées.

### J5 — Mise à jour et retrait du bypass validés sur site

**Préparation** — version cible, patch, sauvegarde des réglages, procédure de mise à jour, recette courte et retour version.

**Test / validation terrain** — vérifier les fonctions modifiées et la réaction effective de la chaîne de coupure selon la procédure retenue.

**Point d’arrêt** — accord de Mathieu avant l’intervention et le retrait du bypass. Clôture après les résultats terrain, avec la version et les réglages laissés sur place.

## Comment franchir un jalon

À chaque jalon, consigner **preuve, résultat, réserves et décision**. La revue vérifie le travail. Le challenge cherche les erreurs ou explications alternatives qui pourraient changer la décision.

Une hypothèse réfutée fait avancer la recherche. Un résultat indéterminé conduit à une investigation ciblée. Les vérifications restent proportionnées au changement.

## Hypothèses encore ouvertes

- Le cycle retire sa demande à l’arrivée malgré le bouton IHM maintenu.
- Le mot d’état simulé diffère du réel et empêche le déclenchement des 1,5 s.
- La version, le mode ou les bypass expliquent une partie des différences entre essais.

Le rôle causal de ces pistes reste à établir. La simulation doit reproduire les équipements par leurs interfaces et laisser les réactions du programme émerger.

## Règles de lecture

Le nom d’une trace est un indice. Recouper mode, étapes et demandes. Une étape interne fixe peut rester mémorisée en manuel.

Distinguer ce qui est **observé, déduit ou encore inconnu**. Tenir compte du pas d’acquisition et des trous de données. Le code actuel peut différer de la version des essais réels.

## Journal

- **3 décembre** — mémo des traces committé, `44b102a`.
- **3 décembre** — essai simulation et plan de suivi consignés.
- **4 décembre** — document raccourci puis jalons J1–J5 ajoutés, avec tests, revues, challenges et décisions de passage. Prochaine action, sélection des extraits.

À chaque reprise, ajouter les preuves nouvelles, le statut des hypothèses et la prochaine action.

[Ouvrir le mémo des traces](https://github.com/MatGros/2026_Projet_YGO_ExcavatriceDragage/blob/44b102a13e801f0372da793f38e2cbc542735896/DOC/WFLOW/MISE_EN_SERVICE/YGO_Memo_Traces_MES_17_18_Novembre_2026.md)
