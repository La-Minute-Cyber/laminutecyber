---
title: "La Poste et La Banque Postale saturées par un DDoS avant Noël"
coverTitle: "La Poste sous DDoS"
coverKicker: "DDoS · 22 décembre 2025"
date: 2025-12-22
showHero: False
tags: ["DDoS", "La Poste", "La Banque Postale", "Déni de service"]
summary: "Le 22 décembre 2025, une attaque par déni de service sature les accès en ligne de La Poste et de La Banque Postale, à trois jours de Noël. Aucune donnée n'est dérobée, mais les services sont perturbés plusieurs jours, et une seconde vague frappe le 1er janvier."
authors:
  - "gabin"
---

Le lundi 22 décembre 2025, à trois jours de Noël, une attaque par déni de service distribué (DDoS) sature les accès internet du groupe La Poste : laposte.fr, le suivi de colis et la banque en ligne de La Banque Postale deviennent inaccessibles ou fortement ralentis. Le groupe assure qu'aucune donnée client n'est touchée : ce type d'attaque vise la disponibilité, pas le vol de données.

![Chronologie de l'attaque, du 22 décembre 2025 au 8 janvier 2026](chronologie.png)

## Une saturation massive, sans intrusion

D'après La Banque Postale, les flux hostiles ont dépassé 366 Gbps en pic — 50 fois le flux habituel — et atteint 2,5 milliards de paquets par seconde. Le 1er janvier, La Poste décrit « plusieurs milliards de tentatives de connexion par seconde » venues de plusieurs millions d'adresses IP : ordinateurs zombis ou objets connectés pris en contrôle à distance. L'attaque vise la porte d'entrée internet, pas les systèmes internes : paiements par carte, retraits, virements et bureaux de poste continuent de fonctionner. Entre le 22 et le 24 décembre, 5,5 millions de colis sont distribués, dont 2 millions le 24.

![Le point de La Poste Groupe sur la vague du 1er janvier](laposte-1er-janvier.png)
*La [page de suivi de l'incident](https://www.lapostegroupe.com/fr/actualite/incident-informatique-du-22-decembre) publiée par La Poste Groupe.*

## Deux vagues, une enquête

Le 26 décembre, le groupe annonce un retour à la normale. Mais le 1er janvier à 3 h 15, une seconde vague frappe : la DGSI et la gendarmerie sont saisies par le parquet de Paris, et plus de 300 spécialistes cyber sont mobilisés. Une enquête pour « entrave au fonctionnement d'un système de traitement automatisé de données » a été ouverte le 23 décembre, confiée à l'Unité nationale cyber et à la DGSI. Le groupe pro-russe NoName057(16) a revendiqué l'attaque, a indiqué le parquet de Paris à franceinfo ; cette revendication n'est pas confirmée judiciairement à ce jour.

## Ce que ça montre

À l'Assemblée nationale le 8 janvier, le ministre de l'Économie Roland Lescure a parlé de « deux attaques extrêmement violentes, à Noël et à la Saint-Sylvestre », saluant des postiers qui ont maintenu livraisons et sécurité des données. L'épisode montre qu'un service public peut tenir sans son accès numérique, si son réseau physique et ses équipes prennent le relais.

## Sources

- [La Poste Groupe : page de suivi de l'attaque informatique du 22 décembre](https://www.lapostegroupe.com/fr/actualite/incident-informatique-du-22-decembre)
- [La Banque Postale : entretien avec Zakaria Moursli, 22 janvier 2026](https://www.labanquepostale.com/newsroom-publications/actualites/2026/cyberattaque-banque-groupe-la-poste.html)
- [Assemblée nationale : question au Gouvernement n° 1157, JO du 8 janvier 2026](https://questions.assemblee-nationale.fr/q17/17-1157QG.htm)
- [franceinfo, 23 décembre 2025 : revendication et ouverture de l'enquête](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/livraisons-a-l-aveugle-paiements-restreints-donnees-personnelles-preservees-ce-que-l-on-sait-de-la-cyberattaque-qui-touche-le-groupe-la-poste-depuis-plus-de-24-heures_7697914.html)
- [Acronis TRU : Cyberthreats Update, janvier 2026](https://www.acronis.com/fr/tru/posts/acronis-cyberthreats-update-january-2026/)
