---
title: "France Titres (ANTS) : 11,7 millions de comptes concernés, la piste d'une faille IDOR"
coverTitle: "11,7 millions de comptes"
coverKicker: "France Titres · 15 avril 2026"
date: 2026-04-21
showHero: False
tags: ["France Titres", "ANTS", "Fuite de données", "IDOR", "Phishing"]
summary: "Le portail français des titres sécurisés a détecté le 15 avril un incident qui aurait exposé les données d'identification de 11,7 millions de comptes. Le mécanisme évoqué, une faille de type IDOR, reste une déclaration d'attaquant non confirmée officiellement."
authors:
    - "gabin"
---

Le mercredi 15 avril, l'Agence nationale des titres sécurisés (ANTS), devenue France Titres en 2024, détecte un incident de sécurité sur ants.gouv.fr, le portail des demandes de passeports et de cartes d'identité. Le ministère de l'Intérieur ne communique que le 20 avril, cinq jours plus tard. Le 21, il avance un chiffre : « 11,7 millions de comptes seraient concernés », particuliers et professionnels.

![Chronologie de l'incident, du 15 au 21 avril 2026](chronologie.png)

## Une faille de type IDOR, selon le blog qui l'a révélée

Le 16 avril, un attaquant se faisant appeler « breach3d » revendique l'intrusion sur un forum et met en vente une base qu'il dit contenir jusqu'à 19 millions de lignes. Le blog FrenchBreaches, qui a échangé avec lui, décrit une faille de type IDOR (Insecure Direct Object Reference) sur une API de moncompte.ants.gouv.fr : en changeant un identifiant dans sa requête, l'attaquant accéderait au dossier d'un autre usager, sans contrôle de droits. Le ministère parle d'investigations en cours : la nature exacte de la faille n'est pas confirmée.

![Extrait du point d'étape du 21 avril 2026 du ministère de l'Intérieur](communique-21-avril.png)
*Le [point d'étape du 21 avril 2026](https://www.interieur.gouv.fr/actualites/communiques-de-presse/point-detape-du-21-avril-2026-concernant-lincident-de-securite-relatif-au-portail-antsgouvfr) publié par le ministère de l'Intérieur.*

## Ce qui a fuité, ce qui n'a pas fuité

Pour les particuliers, il s'agit de données d'identification : identifiant de connexion, civilité, nom, prénoms, adresse électronique, date de naissance, identifiant unique du compte, et selon les comptes adresse postale, lieu de naissance et téléphone. Les comptes professionnels peuvent aussi exposer raison sociale et numéro SIREN. Les investigations excluent à ce stade les pièces jointes des démarches et les données de biométrie. Ces données ne permettent pas, assure le ministère, d'accéder illégitimement à un compte.

## Ce qu'il faut faire

Aucune démarche n'est attendue des usagers, si ce n'est **changer son mot de passe à la prochaine connexion**. Le risque principal est le hameçonnage : avec un nom, une date de naissance et une adresse, un message se faisant passer pour l'ANTS devient crédible. L'incident a été notifié à la CNIL et signalé au parquet de Paris, qui a confié l'enquête à l'Office anti-cybercriminalité. Le ministre Laurent Nuñez a saisi l'inspection générale de l'administration : reste à établir comment une faille aussi élémentaire a pu viser un portail aussi sensible.

## Sources

- [Communiqué du ministère de l'Intérieur, 20 avril 2026](https://www.interieur.gouv.fr/actualites/communiques-de-presse/incident-de-securite-relatif-au-portail-antsgouvfr)
- [Point d'étape du ministère de l'Intérieur, 21 avril 2026](https://www.interieur.gouv.fr/actualites/communiques-de-presse/point-detape-du-21-avril-2026-concernant-lincident-de-securite-relatif-au-portail-antsgouvfr)
- [franceinfo avec AFP, 21 avril 2026](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/informations-personnelles-volees-appel-a-la-vigilance-ce-que-l-on-sait-de-la-fuite-de-donnees-de-l-ants-l-agence-chargee-des-demandes-de-titres-d-identite_7812197.html)
- [BleepingComputer, 21 avril 2026](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/)
- [FrenchBreaches, 20 avril 2026](https://frenchbreaches.com/blog/fuite-massive-a-lants-jusqua-19-millions-de-donnees-sensibles-exposees) et [21 avril 2026](https://frenchbreaches.com/blog/cyberattaque-ants-on-ma-bloque-au-bout-de-3-jours-le-hacker-sort-du-silence)
