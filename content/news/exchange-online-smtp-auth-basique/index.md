---
title: "Exchange Online : l'envoi SMTP en authentification basique coupé par défaut à partir de fin janvier"
coverTitle: "SMTP AUTH coupé"
coverKicker: "Exchange Online · fin janvier 2027"
date: 2026-12-23
format: "article"
showHero: False
tags: ["Microsoft 365", "Exchange Online", "SMTP", "OAuth", "Authentification"]
summary: "Microsoft désactivera à partir de fin janvier 2027 l'envoi de courriels par SMTP AUTH avec identifiant et mot de passe dans Exchange Online. Imprimantes, scanners et logiciels qui n'auront pas migré vers OAuth ne pourront plus envoyer, sauf exemption limitée au 31 mars."
authors:
  - "gabin"
---

Microsoft a confirmé le 23 décembre, dans le message MC1603745 du centre de messages Microsoft 365, la coupure par défaut de l'authentification basique pour l'envoi de courriels par SMTP AUTH dans Exchange Online. Le déploiement commencera fin janvier 2027 et se fera progressivement jusqu'à mi-mars ; Microsoft demande d'agir avant le 29 janvier. Une fois la bascule arrivée sur un tenant, les appareils, applications et scripts qui envoient encore avec un identifiant et un mot de passe ne pourront plus envoyer, sauf exemption.

## Qui est concerné

Toutes les organisations sous Microsoft 365 qui font encore envoyer des courriels par smtp.office365.com avec un simple mot de passe : imprimantes multifonctions qui envoient les numérisations, logiciels métier, alertes de supervision, vieux scripts. Microsoft qualifie cette méthode d'ancienne et de moins sûre, et sa documentation rappelle qu'elle n'est pas compatible avec les paramètres de sécurité par défaut de Microsoft Entra ID.

![Les étapes à suivre avant la coupure de l'envoi SMTP en authentification basique dans Exchange Online](calendrier.png)

## Un calendrier raccourci

En janvier 2026, Microsoft annonçait une désactivation par défaut fin décembre, que les administrateurs pourraient annuler, et une date de retrait définitif fixée au second semestre 2027. Le billet de l'équipe Exchange publié en décembre change la donne : la désactivation est repoussée à fin janvier, mais le réglage `SmtpClientAuthenticationDisabled` ne permet plus d'y échapper. La seule exception passe par un diagnostic en libre-service, limité à 50 boîtes et valable jusqu'au 31 mars 2027. Sous le billet, des administrateurs protestent contre ce délai raccourci ; la seule réponse obtenue annonce de nouvelles informations avant le 31 mars.

![Extrait du billet de l'équipe Exchange de Microsoft sur la désactivation de l'authentification basique pour SMTP AUTH](billet-exchange.png)
*Le [billet de l'équipe Exchange](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078) publié le 16 décembre 2026.*

## Ce qu'il faut faire

Ouvrez dès maintenant le rapport SMTP AUTH Clients Submission du centre d'administration Exchange pour lister les boîtes concernées. Passez chaque appareil ou logiciel à OAuth s'il le permet ; sinon, Microsoft documente le relais SMTP par connecteur ou l'envoi direct. Pour ce qui ne sera pas prêt, demandez l'exemption avec le diagnostic (rôle d'administrateur global ou Exchange requis). Microsoft prévient : les messages bloqués le seront « par conception », sans escalade urgente possible.

## Sources

- [Message MC1603745 du centre de messages Microsoft 365, 23 décembre 2026](https://mc.merill.net/message/MC1603745) (archive publique)
- [Reminder: SMTP AUTH Basic Authentication Will Be Disabled by Default Soon, équipe Exchange, 16 décembre 2026](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078)
- [Exchange Online SMTP AUTH Basic Authentication Deprecation Timeline, équipe Exchange, 27 janvier 2026, révisé le 22 décembre](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835)
- [Configurer un appareil multifonction ou une application pour envoyer du courrier avec Microsoft 365, Microsoft Learn](https://learn.microsoft.com/fr-fr/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365)
