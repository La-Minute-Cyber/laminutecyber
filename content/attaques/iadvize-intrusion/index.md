---
title: "iAdvize : la plateforme française de chat en ligne arrêtée depuis le 27 décembre, tous les comptes utilisateurs copiés"
coverTitle: "iAdvize à l'arrêt"
coverKicker: "Intrusion · 30 décembre 2026"
date: 2026-12-30
format: "article"
showHero: False
tags: ["iAdvize", "SaaS", "Fuite de données", "Prestataire", "E-commerce", "SSO"]
summary: "Un intrus a exporté la liste de tous les comptes utilisateurs et des clients de la plateforme de conversation iAdvize, hors ligne depuis le 27 décembre. L'éditeur nantais demande à ses clients de révoquer les identifiants de leurs outils enregistrés chez lui."
authors:
  - "gabin"
---

La plateforme de conversation en ligne iAdvize, dont l'éditeur nantais revendique plus de 400 e-commerçants clients, est hors ligne depuis le 27 décembre au matin après une intrusion. Chat, messagerie, applications mobiles, API et assistants conversationnels sont arrêtés. Selon la [page d'état](https://status.iadvize.com/incidents/pzkw3vrprtwg) de l'éditeur, un tiers a copié la liste de tous les comptes utilisateurs et celle des clients. Le 30 décembre, la plateforme restait coupée, sans date de reprise.

## Ce qui a été copié

Le 28 décembre, iAdvize a résumé sur cette page le courriel envoyé à ses clients. L'attaquant a exporté tous les comptes de la plateforme, pour tous les clients, y compris les comptes désactivés et supprimés : noms, adresses électroniques, rôles, sites et clés de connexion SSO, sans mot de passe. Chez quelques clients, d'autres données ont été lues ; iAdvize dit les prévenir un par un. Il ne précise ni la porte d'entrée, ni si les conversations des internautes avec les sites marchands sont concernées.

![Schéma : intrusion, comptes copiés, liste des clients, puis identifiants des outils connectés à révoquer](verifications.png)

## Le risque pour les clients

L'inquiétude porte sur les outils que les clients ont reliés à iAdvize, par exemple un logiciel de relation client, en y enregistrant leurs identifiants. L'éditeur n'écrit pas qu'ils ont été volés, mais il demande de les remplacer et de chercher dans les journaux de ces outils tout usage depuis le soir du 26 décembre. Une intrusion chez un prestataire peut ainsi ouvrir la porte de ses clients : c'est ce qui s'est passé avec [le service de tickets d'Ivanti](/attaques/ivanti-itsm-cloud-suspendu/) quelques jours plus tôt.

![Mise à jour du 30 décembre sur la page d'état d'iAdvize](statut-iadvize.png)
*La [page d'état d'iAdvize](https://status.iadvize.com/incidents/pzkw3vrprtwg), mise à jour du 30 décembre 2026.*

## Ce qu'il faut faire

Pour les entreprises clientes : révoquer les identifiants enregistrés dans iAdvize sans en ajouter de nouveaux pour l'instant, contrôler les journaux, prévenir les conseillers que leur nom et leur courriel professionnel ont été copiés, et voir avec le délégué à la protection des données s'il faut notifier la CNIL. iAdvize rappelle qu'il ne demandera jamais un mot de passe ou une clé : un message qui en réclame en son nom est une tentative d'hameçonnage.

## Sources

- [Page d'état d'iAdvize, incident de sécurité, mises à jour du 27 au 30 décembre 2026](https://status.iadvize.com/incidents/pzkw3vrprtwg)
- [Site d'iAdvize](https://www.iadvize.com/fr) et [mentions légales](https://www.iadvize.com/fr/mentions-legales)
