---
title: "ZeroTier : intrusion via une faille zero-day, les utilisateurs de contrôleurs hébergés invités à recréer leurs réseaux"
coverTitle: "ZeroTier piraté"
coverKicker: "Intrusion du 18 au 22 décembre 2026"
date: 2026-12-29
format: "article"
showHero: False
tags: ["ZeroTier", "VPN", "Zero-day", "Intrusion", "MFA"]
summary: "Un attaquant a eu accès aux systèmes de ZeroTier du 18 au 22 décembre via une faille inconnue de Legacy Central. Il aurait pu accéder aux clés des contrôleurs hébergés : l'éditeur demande de recréer ses réseaux et de réinitialiser sa double authentification."
authors:
  - "gabin"
---

ZeroTier, le réseau privé virtuel maillé qui relie les machines de nombreuses PME et particuliers, a subi une intrusion entre le 18 et le 22 décembre. Détectée le 21, elle a été annoncée le 24 au soir, heure du Pacifique, sur la [page de statut](https://status.zerotier.com/posts/details/PEAUZTB) : l'attaquant a atteint le réseau interne, des bases de données, des données de facturation limitées et peut-être les dépôts de code. Surtout, il aurait pu accéder aux clés des contrôleurs hébergés par ZeroTier.

## Pourquoi il faut recréer ses réseaux

Le contrôleur d'un réseau ZeroTier décide quels appareils en font partie. Avec sa clé, un attaquant « sophistiqué » pourrait y ajouter ses propres appareils, écrit l'éditeur. ZeroTier ne peut pas confirmer que ces clés ont été consultées et dit n'en avoir aucune preuve. Mais l'identifiant d'un réseau est lié cryptographiquement à la clé de son contrôleur : reconstruire les serveurs ne suffit pas, seul un réseau créé après l'avis du 24 décembre (17 h, heure du Pacifique) est sûr, selon la [FAQ d'assistance](https://docs.zerotier.com/incident-support-faq/).

![Les quatre étapes pour migrer vers un nouveau réseau ZeroTier](migration.png)

La cause serait une faille zero-day, c'est-à-dire inconnue jusque-là, dans le code de Legacy Central, l'ancienne console d'administration ; elle est corrigée. ZeroTier a changé tous ses identifiants et clés, et va signaler l'attaque aux autorités. Ne sont pas concernés : les contrôleurs autohébergés, les serveurs racines, le logiciel ZeroTier One, qui n'a pas été modifié, et le trafic, chiffré de bout en bout.

## Ce qu'il faut faire

- **Recréer chaque réseau** géré par un contrôleur ZeroTier, avec le bouton « Duplicate this Network », puis y faire entrer chaque appareil. Ne supprimer l'ancien qu'une fois tout vérifié, sous peine de perdre l'accès aux machines distantes.
- **Réinitialiser la double authentification** : supprimer l'entrée ZeroTier de l'application et s'inscrire à nouveau, ou l'activer.
- **Vérifier le compte** : appareils, administrateurs ou réglages inconnus. Les offres gratuites de New Central ont accès aux journaux d'audit jusqu'au 1er février.

![Extrait de la FAQ d'assistance de ZeroTier sur la nécessité de recréer les réseaux](faq-zerotier.png)
*La [FAQ d'assistance de ZeroTier](https://docs.zerotier.com/incident-support-faq/), publiée le 29 décembre 2026.*

Le nombre de comptes touchés et la nature de la faille restent inconnus. Un service hébergé concentre les clés des réseaux de tous ses clients : un contrôleur autohébergé évite ce point unique, pour qui peut l'administrer.

## Sources

- [ZeroTier : page de statut de l'incident, avis du 24 décembre et mise à jour du 27 décembre 2026](https://status.zerotier.com/posts/details/PEAUZTB)
- [ZeroTier : FAQ d'assistance, 29 décembre 2026](https://docs.zerotier.com/incident-support-faq/)
