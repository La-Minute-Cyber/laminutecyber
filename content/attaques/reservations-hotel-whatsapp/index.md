---
title: "Réservations d'hôtel volées et faux WhatsApp : Dayuse, Campanile et une année de fuites chez les prestataires"
coverTitle: "Réservations volées"
coverKicker: "Hôtellerie · décembre 2026"
date: 2026-12-26
format: "dossier"
une: 2026-12-27
showHero: False
tags: ["Dayuse", "Campanile", "Hôtellerie", "WhatsApp", "Hameçonnage", "Prestataire", "Fuite de données"]
summary: "Dayuse, Campanile et le CRM hôtelier Experience CRM confirment en une semaine des accès à des réservations. Le scénario est connu depuis Medialog : les escrocs citent le vrai séjour sur WhatsApp et réclament la carte bancaire."
authors:
    - "gabin"
---

Le 26 décembre, Dayuse, la plateforme française de réservation de chambres d'hôtel en journée, a prévenu ses clients qu'un accès non autorisé à son outil de gestion des réservations avait permis de copier des noms, des numéros de téléphone et des détails de séjours. Les données servent déjà : des escrocs écrivent aux clients sur WhatsApp au nom de l'hôtel, citent la vraie réservation et envoient un lien de paiement. Dans la même semaine, Louvre Hotels Group (Campanile) et le prestataire Experience CRM ont confirmé des incidents comparables. Ce dossier retrace la série de 2026, explique pourquoi l'arnaque fonctionne et ce qu'il faut faire.

## Une semaine, trois incidents

Selon la notification de Dayuse relayée par FrenchBreaches, l'incident concerne les réservations prévues **à partir du 17 décembre 2026**. Les cartes bancaires, les mots de passe et les réservations plus anciennes ne sont pas touchés. Dayuse dit avoir bloqué l'accès et corrigé la faille, et prévient que d'autres tentatives peuvent suivre dans les semaines à venir. Son site contient un rappel de sécurité : ni Dayuse ni l'hôtel ne demandent de payer ou de donner ses coordonnées bancaires « par WhatsApp, SMS ou téléphone ». Le nombre de clients concernés n'est pas communiqué.

Chez Campanile, Louvre Hotels Group dit, dans sa notification relayée par FrenchBreaches, avoir été informé le 18 décembre d'un incident touchant le service de consultation des réservations. Un tiers a eu un accès en lecture et « pourrait en avoir copié une partie » : nom, prénom, e-mail, informations de réservation, dates d'arrivée et de départ. Aucune autre marque du groupe n'est citée, et aucune arnaque liée n'a été signalée à ce stade.

Le 24 décembre, Experience CRM, outil de gestion de la relation client qui revendique plus de 2 000 hôtels, a reconnu dans un courriel consulté par FrenchBreaches qu'« une fuite a eu lieu sur l'un de nos serveurs ». La source de FrenchBreaches décrit des clients qui reçoivent sur WhatsApp des demandes de paiement sous peine d'annulation. Le prestataire n'a publié ni la liste des hôtels concernés, ni le périmètre des données.

## Le précédent Medialog

Ce scénario n'est pas nouveau. À l'automne, Medialog, éditeur français de logiciels de gestion hôtelière, a décrit dans une chronologie technique transmise à ses clients, et consultée par FrenchBreaches, une intrusion du 27 septembre au 5 octobre 2026. L'attaquant a d'abord récupéré la liste d'environ 1 650 comptes d'établissements, puis extrait des données d'occupation des chambres. À partir du 4 octobre, il a copié environ **135 Go de fiches clients complètes provenant d'environ 1 500 établissements** : identité, date et lieu de naissance, coordonnées, numéro de voucher, chambre, statut de la réservation, montant des arrhes. La faiblesse exploitée existait depuis le 29 juin. Pour la période antérieure au 16 septembre, Medialog ne peut ni confirmer ni exclure un accès.

Le Groupement des hôtelleries et restaurations de France (GHR) a ensuite averti que des tentatives d'hameçonnage reprenant de véritables informations de réservation avaient été rapportées. Il a aussi signalé un second incident, détecté le 19 octobre chez Mister Booking, autre logiciel de réservation : selon l'éditeur, un tiers avait obtenu un accès à un serveur de l'application et « a pu extraire une partie significative des données », y compris les documents joints aux dossiers clients. Plus tôt dans l'année, le 14 mai, le loueur de vacances maeva avait identifié un accès non autorisé à des données de préparation des séjours.

![Chronologie des incidents de 2026 chez des acteurs du tourisme](chronologie.png)

## Pourquoi l'arnaque fonctionne

Le point commun de ces incidents est le prestataire : un logiciel de gestion, un CRM, un service de consultation, rarement l'hôtel lui-même. Le client ne connaît souvent pas le nom de l'outil qui détient sa réservation, et apprend la fuite par l'hôtel, quand il l'apprend.

Les données volées suffisent à rendre un message crédible. Le GHR le résume pour les hôteliers : il ne faut pas se fier à une demande de paiement « au seul motif qu'elle reprend des informations exactes sur une réservation ». Le canal aide aussi : les hôtels utilisent parfois WhatsApp pour l'heure d'arrivée ou les clés, un message à cet endroit ne surprend pas. Après la fuite chez Medialog, les messages demandaient de « vérifier » la réservation via un lien menant à une fausse page de carte bancaire. Aucun des prestataires qui ont détaillé leurs données (Medialog, Dayuse, maeva) ne mentionne de numéros de carte : c'est la victime qui les saisit.

![Schéma : du prestataire piraté à la fausse page de paiement](arnaque.png)

## Bruxelles regarde Booking.com

Le problème dépasse les petits éditeurs. Le 21 octobre 2026, la Commission européenne a ouvert une procédure formelle contre Booking.com au titre du règlement sur les services numériques (DSA). L'un des trois volets porte sur les « escroqueries par hameçonnage exploitant les données de réservation et d'invité » de la plateforme. La Commission cherche à savoir si Booking.com a évalué et réduit ces risques avec diligence. L'ouverture de la procédure ne préjuge pas de son issue.

![Annonce de la Commission européenne du 21 octobre 2026 sur Booking.com](procedure-booking.png)
*L'[annonce de la Commission européenne](https://digital-strategy.ec.europa.eu/fr/news/commission-investigate-how-bookingcom-combats-scams-and-fraud-under-digital-services-act) du 21 octobre 2026.*

## Ce qui reste inconnu

Aucune des entreprises citées n'a donné le nombre de clients touchés. On ne sait pas comment les attaquants sont entrés chez Dayuse, Campanile ou Experience CRM, ni s'il s'agit des mêmes. Rien ne permet non plus d'affirmer que ceux qui volent les données sont ceux qui envoient les messages : FrenchBreaches le souligne pour Medialog, et maeva présente les messages reçus par ses clients comme des campagnes « observées plus largement dans le secteur du tourisme ». Deux hôtels, Le Quartier Bercy Square à Paris et le Grand Tétras, ont aussi prévenu leurs clients fin décembre d'une fuite chez « l'un de [leurs] prestataires techniques », sans le nommer ; le lien avec Experience CRM n'est pas établi.

## Ce qu'il faut faire

Pour les voyageurs :

- ne payer qu'aux endroits prévus par la confirmation de réservation : le site ou l'application de la plateforme, ou la réception de l'hôtel ;
- ne jamais cliquer sur un lien de paiement reçu par WhatsApp ou SMS, même s'il cite le bon hôtel et les bonnes dates ;
- en cas de doute, appeler l'hôtel au numéro de la confirmation ou de son site, jamais celui du message ;
- si une carte a été saisie, faire opposition auprès de la banque et surveiller les opérations.

Pour les hôteliers, le GHR rappelle que l'établissement reste responsable du traitement : demander au prestataire le périmètre exact, consigner l'incident dans le registre des violations, notifier la CNIL dans les 72 heures et prévenir les clients en cas de risque élevé. La période des fêtes s'y prête mal : Dayuse comme Campanile concernent des séjours à venir, et les messages arrivent avant l'arrivée à l'hôtel.

## Sources

- [Commission européenne : procédure formelle contre Booking.com au titre du DSA (21 octobre 2026)](https://digital-strategy.ec.europa.eu/fr/news/commission-investigate-how-bookingcom-combats-scams-and-fraud-under-digital-services-act)
- [GHR : incident de sécurité Medialog](https://www.ghr.fr/europe-numerique/actualites/incident-de-securite-medialog-hoteliers-restez-vigilants-face-aux-tentatives-de)
- [GHR : incident de sécurité Mister Booking](https://www.ghr.fr/europe-numerique/informatique/cybersecurite/incident-de-securite-mister-booking-vigilance-face-aux-tentatives-de-phishing?lang=fr)
- [maeva : FAQ sur l'incident de sécurité](https://www.maeva.com/fr-fr/information-securite)
- [Dayuse : site officiel et rappel de sécurité](https://www.dayuse.fr/)
- [FrenchBreaches : notification de Dayuse](https://frenchbreaches.com/alertes/dayuse-cyberattaque-fuite-donnees-reservations-hotels-my4dbd6o7geawvm7az8)
- [FrenchBreaches : notification de Louvre Hotels Group (Campanile)](https://frenchbreaches.com/alertes/campanile-louvre-hotels-cyberattaque-fuite-donnees-reservations-my4c5uzbhgc0skfqsc)
- [FrenchBreaches : courriel d'Experience CRM](https://frenchbreaches.com/alertes/experience-crm-piratage-hotels-fuite-reservations-arnaque-whatsapp-my1lwlsqght9ya1fssj)
- [FrenchBreaches : chronologie technique de Medialog](https://frenchbreaches.com/alertes/medialog-muwvy9ney4pypgf3qff)
