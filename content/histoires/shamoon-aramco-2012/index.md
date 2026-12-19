---
title: "Shamoon : le 15 août 2012, un ver efface 30 000 postes de Saudi Aramco"
coverTitle: "Shamoon"
coverKicker: "Aramco · 15 août 2012"
date: 2026-08-15
showHero: false
tags: ["Shamoon", "Saudi Aramco", "Wiper", "Iran", "Stryker", "Histoire"]
summary: "Le 15 août 2012, le ver Shamoon efface les données d'environ 30 000 postes de Saudi Aramco, sans toucher à la production pétrolière. Quatorze ans plus tard, la même logique de frappe destructive touche le fabricant de dispositifs médicaux Stryker."
authors:
  - "gabin"
---

Le 15 août 2012, pendant les congés de fin de Ramadan, un ver frappe Saudi Aramco, la compagnie pétrolière saoudienne. Shamoon efface environ 30 000 postes : fichiers remplacés par l'image d'un drapeau américain en flammes, secteur de démarrage (MBR) écrasé, machines qui ne redémarrent plus. La production de pétrole, sur des réseaux isolés, n'est pas touchée, mais il faut dix jours à l'entreprise pour rétablir ses services réseau internes.

![Chronologie des attaques destructrices de Shamoon à Stryker](chronologie.png)

## Un ver programmé pour détruire

Symantec l'analyse dès le 16 août 2012 (W32.Disttrack) : propagation sur le réseau local par partages de fichiers et identifiants administrateur volés. Son module destructeur écrit directement sur le disque via un pilote légitime et signé (drdisk.sys). Une chaîne de débogage laissée dans le code — `C:\Shamoon\ArabianGulf\wiper\release\wiper.pdb` — lui donne son nom. Un groupe inconnu, « Cutting Sword of Justice », revendique l'attaque ; des chercheurs la lient à l'Iran, sans confirmation officielle. Leon Panetta, secrétaire à la Défense, la qualifie en octobre 2012 de probablement « l'attaque la plus destructive que le secteur privé ait connue à ce jour ».

## Une lignée qui continue

Shamoon refait surface en novembre 2016 contre des organisations saoudiennes, puis en décembre 2018 dans une variante qui frappe le groupe pétrolier italien Saipem (environ 300 systèmes, selon l'entreprise). Le 11 mars 2026, le groupe Handala — un persona de l'acteur Void Manticore, lié au renseignement iranien (MOIS) selon Check Point et Unit 42 — revendique l'effacement de plus de 200 000 appareils du fabricant de dispositifs médicaux Stryker. Cette fois, aucun malware : les attaquants ont détourné les commandes d'effacement à distance de Microsoft Intune avec des identifiants administrateur compromis. Stryker confirme dans un dépôt à la SEC une « perturbation mondiale de son environnement Microsoft », sans impact selon lui sur les services aux patients. Unit 42 replace cette opération dans la lignée ouverte par Shamoon en 2012 : même logique de représailles destructrices, mais l'outil est devenu l'infrastructure d'administration elle-même.

![Extrait du dépôt 8-K de Stryker](declaration-stryker.png)
*Le [dépôt 8-K de Stryker](https://www.sec.gov/Archives/edgar/data/310764/000119312526104431/d101097d8k.htm) auprès de la SEC, le 12 mars 2026.*

## Ce qu'il faut faire

En 2012, il fallait un ver sur mesure ; en 2026, un compte administrateur compromis suffit. Traiter les consoles d'administration cloud (MDM, Intune) comme des infrastructures critiques : accès juste-à-temps, authentification renforcée, sauvegardes hors ligne.

## Sources

- [Symantec, « The Shamoon Attacks » (W32.Disttrack), 16 août 2012](https://web.archive.org/web/20120818235442/https:/www.symantec.com/connect/blogs/shamoon-attacks)
- [Discours de Leon Panetta sur la cybersécurité, 11 octobre 2012](https://content.govdelivery.com/accounts/USDOD/bulletins/571813)
- [The Register, « Hack on Saudi Aramco hit 30,000 workstations, oil firm admits », 29 août 2012 (communiqué de Saudi Aramco et revendication)](https://www.theregister.com/2012/08/29/saudi_aramco_malware_attack_analysis/)
- [Unit 42, « Shamoon 2: Return of the Disttrack Wiper », 30 novembre 2016](https://unit42.paloaltonetworks.com/unit42-shamoon-2-return-disttrack-wiper/)
- [Unit 42, « Shamoon 3 Targets Oil and Gas Organization », 13 décembre 2018](https://unit42.paloaltonetworks.com/shamoon-3-targets-oil-gas-organization/)
- [Stryker, formulaire 8-K auprès de la SEC, 12 mars 2026](https://www.sec.gov/Archives/edgar/data/310764/000119312526104431/d101097d8k.htm)
- [Check Point Research, « Handala Hack – Unveiling Group's Modus Operandi », 12 mars 2026](https://research.checkpoint.com/2026/handala-hack-unveiling-groups-modus-operandi/)
- [Unit 42, « Iranian Cyber Threat Evolution: From MBR Wipers to Identity Weaponization », 16 mars 2026](https://unit42.paloaltonetworks.com/evolution-of-iran-cyber-threats/)
- [Krebs on Security, « Iran-Backed Hackers Claim Wiper Attack on Medtech Firm Stryker », 11 mars 2026](https://krebsonsecurity.com/2026/03/iran-backed-hackers-claim-wiper-attack-on-medtech-firm-stryker/)
