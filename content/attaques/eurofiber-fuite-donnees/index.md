---
title: "Eurofiber France : une faille dans son outil de tickets expose des milliers de clients"
coverTitle: "Fuite chez Eurofiber"
coverKicker: "Fuite de données · 13 novembre 2025"
date: 2025-11-13
showHero: False
tags: ["Eurofiber", "Fuite de données", "GLPI", "Sous-traitant", "Extorsion"]
summary: "Le 13 novembre 2025, Eurofiber France détecte une intrusion dans sa plateforme de gestion de tickets : des données sont exfiltrées. Selon des chercheurs, plus de 3 600 organisations clientes seraient concernées, dont la SNCF. Le groupe ByteToBreach revendique l'attaque et réclame une rançon."
authors:
  - "gabin"
---

Le 13 novembre 2025, Eurofiber France, filiale du groupe néerlandais Eurofiber, détecte une intrusion dans sa plateforme de gestion des tickets et le portail client ATE : une vulnérabilité logicielle a permis d'exfiltrer des données. Dans son communiqué du 16 novembre, elle assure que la faille a été corrigée dès les premières heures, les services restés opérationnels et les coordonnées bancaires épargnées. Elle a signalé l'incident à la CNIL, notifié l'ANSSI et déposé plainte pour extorsion.

![Chronologie de l'incident Eurofiber, de février à novembre 2025](chronologie.png)

## Ce qui aurait fuité

Eurofiber n'a détaillé ni les données volées ni leur volume. ByteToBreach revendique l'attaque sur un forum et dit détenir les données de 10 000 clients : configurations VPN, identifiants, clés, jetons d'administrateur — des affirmations non vérifiées. D'après la liste de domaines des attaquants, analysée par SOCRadar et le chercheur SaxX, plus de 3 600 organisations seraient concernées : SNCF, Orange, SFR, Airbus, Thales, AXA, des ministères, Auchan ou Decathlon. SaxX estime que ces accès « ouvrent les portes à leurs systèmes de production ».

![Extrait du communiqué d'Eurofiber France](communique-eurofiber.png)
*Le [communiqué d'Eurofiber France](https://www.eurofiber.com/fr-fr/actualites/incident-de-cybersecurite-chez-eurofiber-france), publié le 16 novembre 2025.*

## Un correctif disponible depuis février 2025

Selon SOCRadar et la presse, la plateforme touchée serait GLPI, un logiciel de gestion de tickets, et la faille une injection SQL — un nom qu'Eurofiber a refusé de confirmer à BleepingComputer. 01net rapporte qu'un correctif existait depuis février 2025, sans mise à jour pendant près de dix mois. L'éditeur a publié le 12 février 2025 la version 10.0.18, qui corrige une injection SQL non authentifiée, CVE-2025-24799 (9,8/10 selon le NVD).

## Ce qu'il faut faire

Pour les clients d'Eurofiber, SOCRadar recommande de changer clés SSH, jetons API et configurations VPN partagés via les tickets, et de surveiller les journaux d'authentification. La leçon vaut pour toute entreprise : un outil de support interne mérite le même rythme de correctifs qu'un service exposé, et les secrets n'ont pas leur place dans des tickets. Administrateurs de GLPI, vérifiez votre version.

Comme chez Discord début octobre, c'est la sphère du support qui sert de porte d'entrée — avec ici des accès techniques en jeu. Eurofiber n'a toujours pas dit quel logiciel était touché ni combien de clients sont concernés.

## Sources

- [Communiqué d'Eurofiber France](https://www.eurofiber.com/fr-fr/actualites/incident-de-cybersecurite-chez-eurofiber-france) (16 novembre 2025)
- [NVD : CVE-2025-24799](https://nvd.nist.gov/vuln/detail/CVE-2025-24799) (injection SQL dans GLPI, corrigée en 10.0.18)
- [Release GLPI 10.0.18](https://github.com/glpi-project/glpi/releases/tag/10.0.18) (12 février 2025)
- [BleepingComputer : revendication de ByteToBreach et réponses d'Eurofiber](https://www.bleepingcomputer.com/news/security/eurofiber-france-warns-of-breach-after-hacker-tries-to-sell-customer-data/) (17 novembre 2025)
- [SecurityWeek : identification de GLPI par SOCRadar](https://www.securityweek.com/data-stolen-in-eurofiber-france-hack/)
- [SOCRadar : analyse de la fuite et liste des organisations](https://socradar.io/blog/eurofiber-breach-critical-infrastructure-data-europe/) (17 novembre 2025)
- [01net : alerte de SaxX du 18 novembre et correctif de février 2025](https://www.01net.com/actualites/orange-sfr-sncf-auchan-une-gigantesque-fuite-de-donnees-toucherait-3600-organisations-francaises.html)
