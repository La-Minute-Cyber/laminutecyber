---
title: "alwaysdata : un attaquant 30 heures dans l'infrastructure de l'hébergeur, les secrets des clients extraits"
coverTitle: "Intrusion chez alwaysdata"
coverKicker: "Hébergeur · 15 décembre 2026"
date: 2026-12-18
featured: true
featuredOrder: 3
showHero: False
tags: ["alwaysdata", "Hébergement", "Fuite de données", "France", "RGPD"]
summary: "L'hébergeur français alwaysdata a confirmé le 18 décembre qu'un attaquant a eu accès à toute son infrastructure pendant environ 30 heures, les 15 et 16 décembre. Il a extrait les secrets trouvés sur les serveurs : mots de passe, clés SSH, jetons d'API. Tous les clients doivent les changer."
authors:
    - "gabin"
---

Le 18 décembre, l'hébergeur français alwaysdata a publié un bulletin de sécurité sur une intrusion dans son infrastructure. L'attaquant y est resté environ 30 heures, du 15 décembre à 6 h 55 au 16 décembre vers 13 h 30. Pendant ce temps, écrit l'hébergeur, « il a pu accéder à l'ensemble des données de notre infrastructure, y compris celles de nos clients ». Il a extrait de façon ciblée les secrets qu'il y trouvait.

![Chronologie de l'intrusion chez alwaysdata, du 15 au 18 décembre](chronologie.png)

## Ce que l'attaquant a pris

D'après le bulletin, il a analysé automatiquement les fichiers des serveurs pour y repérer des mots de passe, des clés SSH et des jetons d'API, puis les a extraits. L'hébergeur précise que « de façon ciblée » désigne le type de données recherché, et non certains clients plus que d'autres.

Les fichiers des sites, les bases de données et les données de compte (nom, adresses postale et e-mail, téléphone, IBAN, mais aucun numéro de carte) étaient accessibles ; alwaysdata n'a observé aucune récupération de ces données. Les e-mails hébergés l'étaient aussi, et l'attaquant s'est connecté à des boîtes qui avaient une session ouverte sur le webmail (Roundcube) ; ces sessions ont été fermées.

Le bulletin ne dit ni comment l'attaquant est entré, ni combien de clients sont concernés. La violation a été notifiée à la CNIL et au CERT-FR le 18 décembre à 8 h ; le dépôt de plainte est « en cours ».

## Ce qu'il faut faire

L'hébergeur demande de « considérer comme compromis tous les secrets présents sur nos serveurs » :

- changer le mot de passe du compte alwaysdata et activer la double authentification ;
- renouveler les mots de passe des bases de données, des comptes SSH et FTP et des boîtes e-mail, compromis malgré leur hachage selon l'hébergeur ;
- remplacer les clés SSH ;
- changer les secrets des applications : fichiers de configuration, variables d'environnement, clés de services tiers ;
- vérifier l'intégrité des fichiers et des bases sur la période de l'intrusion.

Les jetons d'API alwaysdata ont déjà été renouvelés le 17 décembre : reste à mettre à jour les applications qui s'en servent. Coordonnées et IBAN ayant été accessibles, méfiez-vous aussi des messages qui se réclameraient d'alwaysdata.

*Mise à jour du 22/12 : alwaysdata a constaté des connexions illégitimes réussies à des boîtes e-mail ; l'article disait qu'aucune récupération d'e-mails n'avait été observée. La CNIL et le CERT-FR ont été notifiés dès le 18/12, et non « en cours ».*

## Sources

- [Bulletin de sécurité d'alwaysdata du 18 décembre 2026, mis à jour le 22 décembre à 16 h 11](https://help.alwaysdata.com/fr/blog/2026-12-18-security-bulletin-december-15-intrusion/)
- [Page de statut d'alwaysdata, incident n° 496](https://status.alwaysdata.com/operation/496/detail/)
