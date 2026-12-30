---
title: "mailcow : une faille de SOGo exploitée donne accès à toutes les boîtes aux lettres, sans compte"
coverTitle: "mailcow et SOGo"
coverKicker: "CVE-2026-160795"
date: 2026-12-28
format: "article"
showHero: False
tags: ["mailcow", "SOGo", "Messagerie", "CVE"]
summary: "Une faille de SOPE, le socle du webmail SOGo, permet de lire les fichiers du serveur sans compte. Dans mailcow, elle mène à toutes les boîtes aux lettres. Le projet signale des attaques et publie un correctif le 28 décembre."
authors:
    - "gabin"
---

Le 28 décembre, le projet mailcow, une suite de messagerie libre installée sur ses propres serveurs, a publié une mise à jour de sécurité qu'il demande d'installer « tout de suite ». Une faille de SOGo, le webmail activé par défaut, permet à n'importe qui de lire les fichiers de son conteneur sans se connecter et, de là, d'accéder à toutes les boîtes aux lettres. mailcow dit avoir reçu des signalements d'exploitation. La faille porte depuis le 29 décembre l'identifiant CVE-2026-160795 (8,7 sur 10).

## Une faille dans le socle de SOGo

La faille est dans SOPE, le cadre logiciel sur lequel repose SOGo, développé par le français Alinto. Selon VulnCheck, qui a attribué la CVE, SOPE ne filtre pas le nom des ressources demandées au serveur web : une requête contenant des séquences « .. », « / » ou « \ » encodées sort des dossiers prévus et renvoie n'importe quel fichier lisible par SOGo.

![Schéma en quatre étapes : requête piégée, sortie du dossier des ressources, lecture de fichiers, accès à toutes les boîtes aux lettres](mecanisme.png)

Selon mailcow, le correctif était dans les sources de SOPE depuis plus de trois semaines, sans aucune version de SOGo qui le contienne. mailcow a donc intégré lui-même la correction dans son image de SOGo. Alinto a publié SOGo et SOPE 5.12.15, qui l'incluent, le 30 décembre. Les installations de SOGo hors mailcow utilisent le même SOPE ; ce qu'un attaquant peut y lire dépend de leur configuration.

![Extrait des notes de version 2026-12b de mailcow : la faille de SOGo permet de lire les fichiers du conteneur sans connexion et d'accéder à toutes les boîtes aux lettres](notes-mailcow.png)
*Extrait des [notes de version 2026-12b](https://mailcow.email/posts/2026/release-2026-12/) de mailcow, 28 décembre 2026.*

## Ce qu'il faut faire

- Mettre à jour vers **mailcow 2026-12b** (`./update.sh`) : les versions 2026-12 et 2026-12a ne sont pas corrigées.
- Si `DOVECOT_MASTER_PASS` est défini dans `mailcow.conf`, le changer après la mise à jour.
- Hors mailcow, installer **SOGo et SOPE 5.12.15**.
- Sans mise à jour possible, couper SOGo (`SKIP_SOGO=y`, ce qui désactive webmail, agendas, contacts et ActiveSync) ou ajouter les trois règles nginx publiées par mailcow, puis redémarrer.

mailcow ne donne ni le nombre de serveurs attaqués, ni d'indices de compromission.

*Mise à jour du 30/12 : Alinto a publié le 30 décembre SOGo 5.12.15 et SOPE 5.12.15, qui contient le correctif de la faille ; les installations de SOGo hors mailcow peuvent désormais être corrigées.*

## Sources

- [mailcow : notes de version 2026-12b](https://mailcow.email/posts/2026/release-2026-12/)
- [NVD : CVE-2026-160795](https://nvd.nist.gov/vuln/detail/CVE-2026-160795)
- [VulnCheck : avis sur SOPE 5.12.14](https://www.vulncheck.com/advisories/sope-through-5.12.14-unauthenticated-path-traversal-file-read-via-woresourcerequesthandler)
- [Alinto : correctif de SOPE](https://github.com/Alinto/sope/commit/3f9f2e92f6a50708ab1e357248b5aa71629960b7)
- [Alinto : journal des versions de SOGo (5.12.15, 30 décembre 2026)](https://github.com/Alinto/sogo/blob/master/CHANGELOG.md)
- [Alinto : journal des modifications de SOPE 5.12.15](https://github.com/Alinto/sope/blob/SOPE-5.12.15/ChangeLog)
- [mailcow : correctif PR #7866](https://github.com/mailcow/mailcow-dockerized/pull/7866)
