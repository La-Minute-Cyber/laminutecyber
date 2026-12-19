---
title: "Collins Aerospace : un rançongiciel renvoie Heathrow, Bruxelles et Berlin à l'enregistrement manuel"
coverTitle: "Collins Aerospace"
coverKicker: "Aéroports · 19 septembre 2025"
date: 2025-09-22
showHero: False
tags: ["Rançongiciel", "Aviation", "Collins Aerospace", "Sous-traitant", "ENISA"]
summary: "Une attaque contre le logiciel d'enregistrement MUSE de Collins Aerospace a désorganisé plusieurs grands aéroports européens pendant près d'une semaine. Le jour le plus difficile, Bruxelles a annulé la moitié de ses départs."
authors:
    - "gabin"
---

Le vendredi 19 septembre au soir, un rançongiciel a touché les systèmes qui font fonctionner MUSE, le logiciel d'enregistrement et d'embarquement de Collins Aerospace, filiale du groupe américain RTX. Dès le samedi, Heathrow, Bruxelles, Berlin et Dublin ont dû enregistrer les passagers et étiqueter les bagages à la main. L'ENISA, l'agence européenne de cybersécurité, a confirmé le lundi qu'il s'agissait d'un rançongiciel.

![Chronologie de l'attaque et vols annulés à Bruxelles](chronologie.png)

## Un seul logiciel pour des dizaines de compagnies

MUSE permet à plusieurs compagnies de partager les mêmes comptoirs, bornes et portes d'embarquement dans un aéroport. Selon RTX, il est utilisé par environ 300 compagnies dans une centaine d'aéroports. Cette mutualisation réduit les coûts, mais une panne chez le fournisseur touche toutes les compagnies d'un même terminal.

Bruxelles a été le plus touché : l'aéroport a demandé aux compagnies d'annuler 140 de ses 276 départs du lundi 22 septembre, parce que Collins ne pouvait pas encore livrer une version saine du système. Selon un message interne de Heathrow cité par la presse britannique, une première tentative de reconstruction a échoué parce que les attaquants étaient encore présents.

![Extrait de la déclaration 8-K de RTX](declaration-rtx.png)
*La [déclaration de RTX](https://www.sec.gov/Archives/edgar/data/101829/000010182925000036/rtx-20250919.htm) à l'autorité boursière américaine, le 24 septembre.*

Dans cette déclaration, RTX précise que les systèmes touchés sont installés sur les réseaux des clients, hors de son propre réseau, et juge l'impact financier non significatif. Le mardi soir, la National Crime Agency britannique a arrêté un homme d'une quarantaine d'années dans le West Sussex, libéré ensuite sous contrôle judiciaire. Des chercheurs relient l'attaque au rançongiciel HardBit, ce qui n'est pas confirmé officiellement.

## Ce que ça montre

L'incident ne vient pas des aéroports mais d'un prestataire commun à beaucoup d'entre eux. Pour un exploitant, la question n'est pas seulement de protéger ses propres systèmes. Il faut aussi savoir combien de temps il peut fonctionner sans un fournisseur critique, et l'avoir testé : Bruxelles a tenu le week-end en maintenant 85 % de ses départs, mais pas au-delà.

## Sources

- [Déclaration 8-K de RTX](https://www.sec.gov/Archives/edgar/data/101829/000010182925000036/rtx-20250919.htm)
- [Communiqué de la NCA sur l'arrestation](https://www.nationalcrimeagency.gov.uk/news/uk-arrest-following-aerospace-cyber-incident)
- [Security Affairs : déclaration de l'ENISA](https://securityaffairs.com/182440/security/eu-agency-enisa-says-ransomware-attack-behind-airport-disruptions.html)
- [AP : annulations à Bruxelles](https://www.adn.com/nation-world/2025/09/21/airport-cyberattack-disrupts-more-flights-across-europe/)
- [VRT : vols annulés en milieu de semaine](https://www.vrt.be/vrtnws/en/2025/09/24/ransomware-cyberattack-6-of-flights-cancelled-at-brussels-airp.consumer/)
