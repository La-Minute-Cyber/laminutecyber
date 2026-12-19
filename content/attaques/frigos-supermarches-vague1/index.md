---
title: "Des pirates réchauffent les frigos de centaines de supermarchés français"
coverTitle: "Frigos piratés"
coverKicker: "Supermarchés · 12 octobre 2026"
date: 2026-10-12
showHero: False
tags: ["Supermarchés", "Danfoss", "Chaîne du froid", "Systèmes industriels", "France"]
summary: "Dans la nuit du 11 au 12 octobre 2026, des pirates ont pris le contrôle à distance de contrôleurs de réfrigération Danfoss dans des centaines de supermarchés français ; ils auraient porté la consigne de température jusqu'à 50 °C, détruisant des stocks de produits frais et surgelés."
authors:
    - "gabin"
---

Dans la nuit du dimanche 11 au lundi 12 octobre 2026, des pirates ont pris le contrôle à distance des systèmes de réfrigération de centaines de supermarchés français. En détournant le dégivrage automatique de contrôleurs Danfoss, ils auraient porté la consigne de température jusqu'à 50 °C, provoquant la destruction de stocks de produits frais et surgelés. Parmi les enseignes touchées : Intermarché, Netto, Coopérative U, Leclerc, Carrefour Market et Monoprix. La presse française évoque 250 à 350 magasins ; Les Mousquetaires annonce 300 magasins Intermarché et Netto, Coopérative U moins d'une centaine des siens.

![Le mécanisme de l'attaque, en quatre étapes](mechanisme-attaque.png)

## Un dégivrage détourné

Normalement, le dégivrage automatique élimine le givre des équipements, environ deux heures par jour selon des professionnels du secteur cités par BFMTV. Cette nuit-là, les pirates l'auraient imposé de façon forcée et continue. Dans certains magasins, l'attaque aurait commencé vers minuit : à l'ouverture, « une vague de chaleur s'est échappée » des réfrigérateurs, rapporte BFMTV. Le vecteur d'intrusion dans les contrôleurs, qui faisaient tourner d'anciennes versions du logiciel Danfoss, n'était pas déterminé le 12 octobre.

## Des contrôleurs exposés sur Internet

Ces systèmes se pilotent via une interface web, souvent joignable depuis Internet. La CISA avait documenté dès 2025 deux failles dans les contrôleurs Danfoss AK-SM 8xxA : un contournement d'authentification (CVE-2025-41450, corrigé en R4.2) et une injection de commande menant à l'exécution de code à distance (CVE-2025-41451, corrigée en R4.3.1). En août 2026, les chercheurs de Team82 (Claroty) ont publié une recherche intitulée « Freeze the Controller, Defrost the Food » qui recensait des milliers d'interfaces de gestion exposées. Le 12 octobre, le chercheur Baptiste Robert (Predicta Lab) comptait 2 752 systèmes Danfoss accessibles en ligne, dont 1 590 en France, selon BleepingComputer.

![Extrait de la recherche de Claroty Team82](claroty-team82.png)
*La [recherche de Claroty Team82](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers), publiée le 9 août 2026.*

## Ce qu'il faut faire

Pour les exploitants, deux leçons : ces interfaces ne devraient pas être joignables depuis Internet — c'est la porte d'entrée décrite par Team82 — et le firmware doit être à jour (R4.2 et R4.3.1 corrigent les failles documentées par la CISA). Le parquet de Paris a ouvert une enquête pour identifier les victimes et établir le lien avec les dommages signalés, pertes de denrées et départs de feu. Reste à établir comment les pirates sont entrés dans les contrôleurs.

## Sources

- [Avis CISA ICSA-25-140-03 : Danfoss AK-SM 8xxA Series](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-03)
- [Claroty Team82 : « Freeze the Controller, Defrost the Food », 9 août 2026](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)
- [BleepingComputer : « Cyberattack shuts down refrigerators at French supermarkets », 12 octobre 2026](https://www.bleepingcomputer.com/news/security/cyberattack-shuts-down-refrigerators-at-french-supermarkets/)
- [BFMTV : « La température est montée jusqu'à 50 degrés… », 12 octobre 2026](https://www.bfmtv.com/economie/consommation/la-temperature-est-montee-jusqu-a-50-degres-une-cyberattaque-contre-les-systemes-frigorifiques-provoque-la-destruction-de-produits-frais-dans-des-centaines-d-intermarche-et-de-super-u_AN-202610120327.html)
