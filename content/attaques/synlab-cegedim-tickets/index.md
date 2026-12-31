---
title: "SYNLAB France : données de santé et numéros de Sécurité sociale de patients volés dans un ancien outil de tickets de Cegedim"
coverTitle: "SYNLAB France"
coverKicker: "Vol de données · 29 décembre 2026"
date: 2026-12-29
format: "article"
une: 2026-12-31
showHero: False
tags: ["SYNLAB", "Cegedim", "Ivanti", "Santé", "Fuite de données", "Prestataire"]
summary: "Le réseau de laboratoires SYNLAB France prévient ses patients que d'anciens tickets de support informatique, volés le 10 décembre dans un outil Ivanti exploité par Cegedim, contenaient des données de santé, des numéros de Sécurité sociale et des données bancaires."
authors:
  - "gabin"
---

Le réseau de laboratoires d'analyses SYNLAB France, près de 380 sites de prélèvement, a prévenu ses patients le 29 décembre que leurs données avaient été volées chez un prestataire. Selon son [alerte](https://www.synlab.fr/alertergpddec2026/), un attaquant a téléchargé le 10 décembre tout le contenu de « SM managers », l'ancien outil de tickets de support informatique du réseau, édité par Ivanti et fourni par Cegedim. Les tickets contenaient des données de santé et, plus rarement, des numéros de Sécurité sociale et des données bancaires. SYNLAB évoque un risque de chantage et ne donne pas le nombre de patients.

## Des patients dans les tickets du support

L'outil ne sert plus, et les systèmes de prise en charge des patients ne sont pas touchés, selon SYNLAB. Mais les anciens tickets y restaient : surtout des noms, prénoms et courriels, aussi des données de santé, des adresses et des numéros de téléphone, et en plus faible volume une localisation, le numéro de Sécurité sociale ou des données bancaires. Le GIE du réseau a été informé le 15 décembre ; la CNIL a été notifiée dans le délai légal de 72 heures.

![Chronologie de l'incident, des correctifs d'Ivanti le 8 décembre à l'alerte de SYNLAB France le 29 décembre](chronologie.png)

![Extrait de l'alerte de SYNLAB France listant les données contenues dans les anciens tickets, des noms aux numéros de Sécurité sociale](alerte-synlab.png)
*L'[alerte cybersécurité de SYNLAB France](https://www.synlab.fr/alertergpddec2026/), publiée le 29 décembre 2026.*

## Une attaque pendant la pose des correctifs

Cegedim avait annoncé l'intrusion dès le [12 décembre](https://www.cegedim.fr/Communique/InformationCybersecurite_12122026.pdf), sans nommer ses clients : une application Ivanti ITSM utilisée pour les tickets par « certains clients » de son activité d'infogérance a subi une exfiltration de données, « alors même que nos services procédaient au déploiement des correctifs » publiés par Ivanti. L'éditeur avait corrigé plusieurs failles de sa version installée chez les clients le 8 décembre. D'autres clients de cet outil ont pu être touchés : aucun ne s'est encore fait connaître.

## Ce qu'il faut faire

Si vous êtes passé dans un laboratoire SYNLAB, méfiez-vous des messages au nom de l'Assurance maladie, d'une mutuelle ou d'une banque, même s'ils citent des informations exactes. Vérifiez toute demande inhabituelle en rappelant l'organisme, et signalez toute tentative de chantage ou d'usurpation à la police ou à la gendarmerie. Le 21 décembre, Ivanti a d'ailleurs suspendu [la version cloud de cet outil](/attaques/ivanti-itsm-cloud-suspendu/), après un vol de secrets de clients.

## Sources

- [Alerte cybersécurité de SYNLAB France, 29 décembre 2026](https://www.synlab.fr/alertergpddec2026/)
- [Information cybersécurité de Cegedim (PDF), 12 décembre 2026](https://www.cegedim.fr/Communique/InformationCybersecurite_12122026.pdf)
- [Bulletin de sécurité Ivanti AV26-1242, Centre canadien pour la cybersécurité, 8 décembre 2026](https://www.cyber.gc.ca/fr/alertes-avis/bulletin-securite-ivanti-av26-1242)
- [Présentation du réseau SYNLAB France](https://www.synlab.fr/decouvrir-synlab/)
