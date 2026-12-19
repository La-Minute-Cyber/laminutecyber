---
title: "Rapport ESET : les groupes APT étatiques, entre espionnage et destruction"
coverTitle: "Groupes APT"
coverKicker: "ESET · T2–T3 2026"
date: 2026-11-09
showHero: true
tags: ["ESET", "APT", "Espionnage", "Biélorussie"]
summary: "Le rapport d'ESET sur l'activité des groupes APT entre avril et septembre 2026 documente la première cyberattaque destructive menée en Europe par un groupe aligné sur la Biélorussie, dans un paysage dominé par la Chine, la Russie et la Corée du Nord."
authors:
  - "gabin"
---

ESET a publié le 28 octobre son rapport sur l'activité des groupes APT, qui couvre les opérations observées entre avril et septembre 2026 (synthèse en français le 9 novembre). Le fait marquant : selon l'éditeur, la première cyberattaque destructive documentée en Europe par un groupe aligné sur la Biélorussie. Fin mai, FrostyNeighbor a déployé un effaceur de données contre une entreprise manufacturière ukrainienne jouant un rôle important dans les transports.

## Quatre pays concentrent l'activité

D'après la télémétrie d'ESET, les groupes alignés sur la Chine représentent 29,2 % des sources d'attaques observées sur la période, devant la Russie (28,6 %), la Corée du Nord (21,1 %) et la Biélorussie (8,1 %) ; l'Iran suit avec 5,4 %.

![Répartition des sources d'attaques APT observées par ESET](sources-attaques.png)
*Parts des sources d'attaques suivies par ESET entre avril et septembre 2026. Source : ESET, APT Activity Report T2-T3 2026, p. 6.*

## L'espionnage vise les semi-conducteurs et les développeurs

En Asie, des groupes alignés sur la Chine ont ciblé des organisations taïwanaises des semi-conducteurs, dont un distributeur de composants et, via Flax Typhoon, une entreprise chimique. DeceptiveDevelopment, aligné sur la Corée du Nord, est passé des faux entretiens d'embauche à la compromission de la chaîne logicielle : identifiants de développeurs volés, code malveillant injecté dans des dépôts puis diffusé via npm, PyPI ou Packagist. Lazarus a de son côté repris le ciblage du secteur des drones, à l'aide de leurres de recrutement.

## L'IA accélère, sans automatiser

ESET a observé des groupes APT utiliser l'IA pour écrire du code ou fabriquer des leurres. Dans un cas, UAC-0099, un groupe aligné sur la Russie, a glissé dans un script une demande factice d'instructions pour fabriquer une arme nucléaire, apparemment pour déclencher les garde-fous des outils d'analyse. L'éditeur ne constate toutefois pas d'opérations entièrement autonomes : les opérateurs humains restent aux commandes.

## Ce qu'il faut faire

Le rapport rappelle une urgence concrète : une campagne en Ukraine a exploité des serveurs de messagerie MDaemon via la faille CVE-2025-8088, sans interaction de l'utilisateur. Le correctif est disponible depuis la version 26.0.4, publiée le 25 août 2026 : **à installer sans attendre** sur les serveurs exposés. Côté surveillance, les défenseurs ont un acteur de plus à suivre : les groupes alignés sur la Biélorussie, qu'ESET décrit comme des relais des priorités russes.

## Sources

- [ESET APT Activity Report Q2 2026–Q3 2026 (PDF)](https://web-assets.esetstatic.com/blog/en/papers/threat-reports/eset-apt-activity-report-q2-2026-q3-2026.pdf)
- [Synthèse en anglais, WeLiveSecurity, 28 octobre 2026](https://www.welivesecurity.com/en/eset-research/eset-apt-activity-report-q2-2026-q3-2026/)
- [Synthèse en français, WeLiveSecurity, 9 novembre 2026](https://www.welivesecurity.com/fr/dernieres-recherches/rapport-eset-sur-les-activites-apt-t2t3-2026/)
