---
title: "Ivanti suspend son service ITSM dans le cloud : des secrets d'intégration volés utilisés contre Microsoft 365"
coverTitle: "Ivanti ITSM suspendu"
coverKicker: "Ivanti Cloud · 21 décembre 2026"
date: 2026-12-21
format: "article"
showHero: False
tags: ["Ivanti", "ITSM", "Microsoft 365", "Entra ID", "Supply chain", "SaaS"]
summary: "Ivanti a suspendu le 21 décembre son service de gestion des services informatiques dans le cloud. Une base de secrets confiés par ses clients a été consultée, et ces secrets ont servi à se connecter à des environnements Microsoft 365."
authors:
    - "gabin"
---

Le 21 décembre à 3 h 22 UTC, Ivanti a suspendu son outil de service desk IT Service Management (ITSM) hébergé dans le cloud, « pour contenir un incident de sécurité ». Selon l'avis client de l'éditeur, cité par la société de sécurité Nomios, une base de données contenant les identifiants que les clients avaient confiés au service a été consultée, et certains ont été utilisés contre un nombre limité d'environnements clients. Aucune date de reprise n'est annoncée.

![Chronologie de l'incident Ivanti ITSM du 17 au 21 décembre 2026](chronologie.png)

## Des connexions sans mot de passe ni MFA

Ces identifiants sont ceux des intégrations, qui permettent au service desk de lire une boîte mail ou d'interroger l'annuaire de l'entreprise. Une intégration se connecte comme une application, avec son propre secret. Qui détient ce secret s'authentifie donc sans mot de passe d'utilisateur ni double authentification, avec tous les droits accordés à l'application.

C'est ce que Nomios a observé à partir du 20 décembre vers 1 h 38 UTC : des connexions, échouées ou réussies, sur des applications Microsoft Entra liées à Ivanti, puis des requêtes Microsoft Graph sur l'annuaire et les ressources accessibles. Selon Nomios, Ivanti attribue l'attaque à des outils automatisés à base d'IA, dont un nommé ARTEX, qui détournent des fonctions légitimes du produit, et ne croit pas à l'exploitation d'une faille inconnue.

![Page de statut d'Ivanti Cloud annonçant la suspension du service ITSM](statut-ivanti.png)
*La [page de statut d'Ivanti Cloud](https://status.ivanticloud.com/incidents/7s1snlgcr914), incident ouvert le 21 décembre 2026.*

## Ce qu'il faut faire

Selon The Hacker News, Ivanti demande désormais à ses clients de renouveler tous les identifiants confiés au service, messagerie et gestion des identités en premier. Côté Microsoft 365, Nomios recommande de :

- lister les applications Entra liées à Ivanti et leurs droits, en particulier `Mail.ReadWrite`, `Mail.Send`, `User.Read.All` et `Directory.Read.All` ;
- renouveler leurs secrets, vérifier que les anciens ne fonctionnent plus et qu'aucun secret n'a été ajouté à leur insu ;
- chercher dans les journaux de connexion des principaux de service les connexions inhabituelles, puis ce qu'elles ont fait dans Microsoft Graph et Exchange.

Reste à savoir combien de clients ont vu leurs données consultées : selon The Hacker News, Ivanti dit n'en connaître qu'une poignée, prévenus directement. L'attribution à un outil automatisé rejoint [le rapport publié le même jour par le CERT-FR](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/), qui constate une hausse des compromissions de masse facilitées par l'IA agentique.

*Mise à jour du 22/12 : selon The Hacker News, Microsoft attribue l'activité à une campagne qu'il nomme Storm-3429, active depuis le 19 décembre ; Ivanti demande désormais de renouveler tous les secrets confiés au service.*

## Sources

- [Page de statut Ivanti Cloud : suspension du service ITSM](https://status.ivanticloud.com/incidents/7s1snlgcr914)
- [Page de statut Ivanti Cloud : perturbations du 18 au 21 décembre](https://status.ivanticloud.com/incidents/25bwc1m88sl6)
- [Nomios UK : constats du SOC et recommandations, 21 décembre 2026](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)
- [CERT-FR : menace associée aux environnements agentiques offensifs (CERTFR-2026-CTI-011)](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/)
- [Avis client d'Ivanti](https://forums.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident) (connexion requise)
- [The Hacker News : suspension du service](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html)
- [The Hacker News : Microsoft relie l'activité à Storm-3429, 22 décembre 2026](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)
