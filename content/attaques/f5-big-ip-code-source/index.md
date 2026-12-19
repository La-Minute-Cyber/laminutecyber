---
title: "F5 : un acteur étatique a volé du code source de BIG-IP et des informations sur des failles non publiées"
coverTitle: "Code source BIG-IP volé"
coverKicker: "F5 · 15 octobre 2025"
date: 2025-10-15
showHero: False
tags: ["F5", "BIG-IP", "Code source", "CISA", "Acteur étatique"]
summary: "Le 15 octobre 2025, F5 révèle qu'un acteur étatique a dérobé une partie du code source de BIG-IP et des informations sur des vulnérabilités non divulguées. La CISA émet une directive d'urgence pour les agences fédérales américaines."
authors:
    - "gabin"
---

Le 15 octobre 2025, F5 révèle à la SEC qu'un acteur étatique très sophistiqué a maintenu un accès persistant à certains de ses systèmes, découvert le 9 août. Des fichiers ont été exfiltrés, contenant des portions du code source de BIG-IP et des informations sur des vulnérabilités non divulguées. Le même jour, la CISA américaine émet une directive d'urgence.

![Chronologie de l'incident F5, de la détection à la directive de la CISA](chronologie.png)

## Ce qui a été volé

L'accès a touché l'environnement de développement de BIG-IP et une plateforme interne de connaissances d'ingénierie. F5 assure n'avoir trouvé aucune preuve de modification de sa chaîne de production logicielle (validée par NCC Group et IOActive), ni d'accès à ses systèmes CRM, financier ou de support. Mais certains fichiers volés contenaient des informations de configuration sur « un petit pourcentage » de clients. F5 dit ne connaître aucune faille critique non divulguée, ni exploitation active.

## Pourquoi la CISA tire la sonnette d'alarme

![Extrait de la directive d'urgence ED 26-01 de la CISA](directive-cisa.png)
*La [directive ED 26-01](https://www.cisa.gov/news-events/directives/ed-26-01-mitigate-vulnerabilities-f5-devices) publiée par la CISA le 15 octobre 2025.*

Pour la CISA, le code volé confère à l'attaquant un « avantage technique » : analyser le code pour y trouver des failles zero-day et développer des exploits ciblés. L'agence parle d'une « menace imminente » pour les réseaux fédéraux utilisant des produits F5. La directive ED 26-01 impose aux agences fédérales de recenser leurs appareils F5, de vérifier que leurs interfaces d'administration ne sont pas exposées sur internet et d'appliquer les mises à jour avant le 22 octobre (F5OS, TMOS, BIG-IQ, BNK/CNF), puis le 31 octobre pour les autres.

## Ce qu'il faut faire

Toute organisation utilisant BIG-IP est concernée : F5 a publié des mises à jour pour BIG-IP, F5OS, BIG-IQ, BIG-IP Next for Kubernetes et les clients APM, à appliquer rapidement, avec son guide de chasse aux menaces et une journalisation vers un SIEM. F5 offre aussi aux clients sous contrat de support un abonnement gratuit à l'EDR Falcon de CrowdStrike jusqu'au 14 octobre 2026.

Selon SecurityWeek, qui cite des chercheurs de Google et de Mandiant, l'attaque serait le fait d'un groupe suivi sous le nom UNC5221 ; Bloomberg rapporte que F5 le croit lié à la Chine. Ni F5 ni la CISA ne confirment cette attribution. Le département de la Justice avait autorisé F5, le 12 septembre, à retarder la divulgation. Reste à savoir ce que l'attaquant fera des informations volées sur des failles non publiées.

## Sources

- [Déclaration 8-K de F5 à la SEC](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ffiv-20251015.htm)
- [Communiqué « F5 Security Incident », exhibit 99.1 du 8-K](https://www.sec.gov/Archives/edgar/data/1048695/000104869525000149/ex99110152025.htm)
- [Alerte de la CISA du 15 octobre 2025](https://www.cisa.gov/news-events/alerts/2025/10/15/cisa-directs-federal-agencies-mitigate-vulnerabilities-f5-devices)
- [Directive d'urgence ED 26-01 de la CISA](https://www.cisa.gov/news-events/directives/ed-26-01-mitigate-vulnerabilities-f5-devices)
- [SecurityWeek : attribution et réactions](https://www.securityweek.com/f5-hack-attack-linked-to-china-big-ip-flaws-patched-governments-issue-alerts/)
