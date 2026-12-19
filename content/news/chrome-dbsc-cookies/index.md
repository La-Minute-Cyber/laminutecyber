---
title: "Chrome lie les cookies de session à l'appareil pour contrer les infostealers"
coverTitle: "Cookies liés à l'appareil"
coverKicker: "Chrome 146 · Windows"
date: 2026-06-01
showHero: False
tags: ["Chrome", "Google", "Cookies", "Infostealer", "DBSC"]
summary: "Google a passé DBSC en disponibilité générale dans Chrome pour Windows : chaque session est liée cryptographiquement à l'appareil, ce qui prive de valeur les cookies volés par les infostealers. Activé par défaut pour les comptes Google Workspace fin mai 2026."
authors:
    - "gabin"
---

Fin mai 2026, Google a activé par défaut DBSC (Device Bound Session Credentials) dans Chrome pour Windows pour les comptes Google Workspace ; la fonctionnalité est également disponible pour les abonnés Workspace Individual et les utilisateurs à compte Google personnel. Le déploiement graduel a commencé le 25 mai. Annoncé en avril 2024, il lie chaque session à l'appareil qui l'a ouverte pour priver de valeur les cookies volés.

![Le mécanisme DBSC en quatre étapes](dbsc-etapes.png)

## Un cookie volé ne suffit plus

Les infostealers, comme la famille LummaC2 citée par Google, dérobent les cookies de session pour entrer dans les comptes sans mot de passe : le vol, après la connexion, contourne la double authentification. Jusque-là, la parade était réactive. DBSC inverse la logique : la session est liée à une paire de clés générée dans le module matériel de l'appareil (TPM sous Windows), dont la clé privée ne sort pas. Le site ne renouvelle ses cookies de courte durée que si le navigateur prouve détenir cette clé. Exfiltré ailleurs, le cookie expire sans donner accès au compte. Google observe une « réduction significative » du vol de session sur les sessions protégées, sans publier de chiffre.

![L'annonce de disponibilité générale de DBSC](annonce-workspace.png)
*L'[annonce de Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/05/prevent-account-takeovers-with-DBSC-now-generally-available-in-the-Chrome-browser-for-Windows.html), le 28 mai 2026.*

## Qui est concerné

Il faut **Chrome 146 ou plus récent sous Windows** et un TPM, standard sur la plupart des PC Windows 11. L'extension à macOS (Secure Enclave) est annoncée pour une prochaine version, sans date. DBSC ne s'applique qu'aux nouvelles sessions : les utilisateurs déjà connectés doivent se reconnecter.

## Ce qu'il faut faire

Côté Google Workspace, rien à activer : c'est activé par défaut, sans réglage administrateur ni utilisateur. Les admins peuvent suivre les liaisons dans les logs d'audit et exiger des sessions liées via Context-Aware Access. Côté sites web, il faut ajouter des points d'accès d'enregistrement et de renouvellement, le navigateur gérant la cryptographie. Le protocole est développé en standard ouvert au W3C avec Microsoft, après deux origin trials auxquels Okta a participé.

Google prépare la suite : étendre la liaison à l'identité fédérée (SSO) et explorer des clés logicielles pour les appareils sans puce dédiée. En attendant, la protection reste limitée à Chrome sous Windows et aux sites qui l'adoptent.

## Sources

- [Blog Google Security : « Protecting Cookies with Device Bound Session Credentials » (9 avril 2026)](https://blog.google/security/protecting-cookies-with-device-bound-session-credentials/)
- [Google Workspace Updates : disponibilité générale de DBSC (28 mai 2026)](https://workspaceupdates.googleblog.com/2026/05/prevent-account-takeovers-with-DBSC-now-generally-available-in-the-Chrome-browser-for-Windows.html)
- [Aide Google Workspace : « Prevent cookie theft with session binding »](https://knowledge.workspace.google.com/admin/security/prevent-cookie-theft-with-session-binding)
- [Blog Chromium : « Fighting cookie theft using device bound sessions » (2 avril 2024)](https://blog.chromium.org/2024/04/fighting-cookie-theft-using-device.html)
- [Spécification DBSC au W3C](https://github.com/w3c/webappsec-dbsc)
