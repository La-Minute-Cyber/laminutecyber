---
title: "Foxit : une faille de l'Admin Console exploitée pour voler des secrets Entra ID, à supprimer par les clients"
coverTitle: "Foxit, secrets volés"
coverKicker: "Intrusion · 31 décembre 2026"
date: 2026-12-31
format: "article"
une: 2027-01-02
showHero: False
tags: ["Foxit", "Microsoft Entra ID", "Microsoft 365", "SaaS", "Supply chain", "Secrets"]
summary: "Des attaquants ont exploité une faille d'autorisation entre clients de la Foxit Admin Console et lu des secrets d'intégration, dont ceux de la synchronisation avec Microsoft Entra ID. Le correctif ne révoque pas les clés volées : les administrateurs doivent les supprimer eux-mêmes."
authors:
  - "gabin"
---

L'éditeur de logiciels PDF Foxit a publié le 31 décembre un [avis de sécurité](https://www.foxit.com/support/security-advisories/) sur une attaque visant ses systèmes, dont la Foxit Admin Console, sa console d'administration en ligne. Les attaquants ont exploité une faille d'autorisation entre clients (« cross-tenant ») : ils ont pu accéder à des réglages d'intégration et à des identifiants de clients. Foxit a observé des connexions non autorisées à des applications Microsoft Entra ID de ses clients. Selon une mise à jour du 1er janvier, les réglages de connexion d'environ 11 000 organisations ont pu être lus ; chez 4 500 à 5 000 d'entre elles, des identifiants ont pu être exposés.

## Un secret qui ouvre l'annuaire

Pour synchroniser les utilisateurs d'Entra ID, l'annuaire de Microsoft 365, chaque client enregistre dans la console le secret d'une application Entra. Avec ce secret, un attaquant peut interroger l'annuaire par Microsoft Graph, plus ou moins largement selon les droits accordés à l'application. Foxit a publié un correctif d'urgence, mais il ne révoque pas les secrets déjà lus : c'est aux clients de le faire.

![Chronologie : activité non autorisée le 24 novembre, détection le 29 décembre, blocage des adresses IP et avis le 31 décembre](chronologie.png)

Selon l'avis, la première activité liée à l'incident remonte au 24 novembre, plus d'un mois avant la détection. Foxit dit n'avoir trouvé aucun lien avec quatre failles signalées auparavant.

![Début de l'avis de sécurité de Foxit du 31 décembre 2026](avis-foxit.png)
*L'[avis de sécurité de Foxit](https://www.foxit.com/support/security-advisories/), 31 décembre 2026.*

## Ce qu'il faut faire

Foxit demande d'agir même sans signe d'intrusion :

- dans le centre d'administration Entra, supprimer le secret client de l'application de synchronisation Foxit, ainsi que tout secret plus ancien ou de remplacement, et ne pas en recréer tant que Foxit ne l'a pas autorisé ;
- dans les journaux de connexion des principaux de service, filtrer sur cette application et chercher l'adresse **149.88.98.71**, sans s'y limiter ;
- vérifier ses droits : un rôle Azure, un accès au courrier ou une permission d'écriture justifie une enquête prioritaire ;
- exporter les journaux d'audit et de connexion avant la fin de leur durée de conservation, et revoir l'authentification SAML et les autres intégrations ;
- changer le mot de passe des comptes Foxit et eSign, et révoquer les clés de l'API eSign.

Les prestataires qui gèrent la console pour plusieurs clients doivent contrôler chacun d'eux. Dix jours plus tôt, c'est [le service de tickets d'Ivanti](/attaques/ivanti-itsm-cloud-suspendu/) qui avait servi de point d'entrée vers des applications Entra de ses clients.

*Mise à jour du 02/01 : Foxit chiffre désormais les organisations concernées ; l'attaque, pas encore contenue, a aussi touché Foxit eSign, Foxit Account et des systèmes internes.*

## Sources

- [Foxit, mise à jour de l'avis de sécurité du 1er janvier 2027 « Update on Cybersecurity Incident; Investigation Identifies Additional Affected Services »](https://www.foxit.com/support/security-advisories/)
- [Foxit, avis de sécurité du 31 décembre 2026 « Coordinated Cyberattack Affecting Foxit Systems, Including Foxit Admin Console »](https://www.foxit.com/support/security-advisories/)
