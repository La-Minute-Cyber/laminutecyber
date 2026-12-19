---
title: "EUVD : l'Europe ouvre sa propre base de vulnérabilités, en complément du CVE"
coverTitle: "EUVD"
date: 2025-06-23
showHero: True
tags: ["EUVD", "ENISA", "NIS2", "CVE"]
summary: "Prévue par NIS2, la base européenne de vulnérabilités de l'ENISA est en ligne depuis mai. Elle arrive quelques semaines après la frayeur autour du financement du programme CVE."
authors:
    - "lucas"
---

Depuis le 13 mai, l'ENISA, l'agence européenne de cybersécurité, met en ligne la [European Vulnerability Database](https://euvd.enisa.europa.eu/) (EUVD). Le projet était prévu par la directive NIS2, qui charge l'agence de tenir un registre européen des vulnérabilités connues publiquement.

## Ce qu'on y trouve

Pour chaque vulnérabilité, l'EUVD donne un identifiant propre (EUVD-2025-xxxxx) et l'identifiant CVE correspondant quand il existe, le produit et les versions touchés, le score de gravité, l'état d'exploitation et les liens vers les avis des éditeurs et des CSIRT. Elle propose trois vues pratiques : les vulnérabilités critiques, celles activement exploitées, et celles coordonnées par des CSIRT européens.

En pratique, elle joue un rôle proche de celui de la NVD américaine : elle n'invente pas une nouvelle numérotation concurrente, elle agrège et enrichit des informations publiées ailleurs. L'ENISA est d'ailleurs elle-même autorité de numérotation CVE (CNA).

## Pourquoi maintenant

Le calendrier tient à NIS2, mais le contexte a donné un écho particulier au lancement. Mi-avril, le contrat du gouvernement américain avec MITRE, qui gère le programme CVE, a failli ne pas être renouvelé. La CISA l'a prolongé au dernier moment, pour onze mois. Pendant quelques heures, toute la gestion des vulnérabilités dans le monde, qui repose sur les identifiants CVE, a semblé menacée.

L'ENISA insiste sur la complémentarité avec le CVE, pas la concurrence. Mais disposer d'une base sous contrôle européen réduit la dépendance à un programme financé par un seul gouvernement.

## Ce que ça change pour vous

Pas grand-chose à court terme : les identifiants CVE restent la référence et vos outils continueront de les utiliser. L'EUVD est surtout utile pour sa vue sur les vulnérabilités exploitées et sur les avis des CSIRT européens. Elle prendra plus de poids avec le Cyber Resilience Act, qui obligera les fabricants à signaler à l'ENISA les vulnérabilités activement exploitées dans leurs produits.

## Sources

- [Annonce de la Commission européenne](https://digital-strategy.ec.europa.eu/en/news/eu-launches-european-vulnerability-database-boost-its-digital-security)
- [Annonce de l'ENISA](https://www.enisa.europa.eu/news/consult-the-european-vulnerability-database-to-enhance-your-digital-security)
- [The Register sur le lancement](https://theregister.com/2025/05/13/eu_security_bug_database)
