---
title: "Patch Tuesday de juillet : Microsoft corrige 570 failles d'un coup"
coverTitle: "570 failles d'un coup"
coverKicker: "Microsoft · 14 juillet 2026"
date: 2026-07-14
showHero: false
tags: ["Microsoft", "Patch Tuesday", "Windows", "Zero-day", "IA"]
summary: "Le 14 juillet 2026, Microsoft a publié son Patch Tuesday le plus fourni de 2026 : 570 failles corrigées selon les décomptes de la presse spécialisée, dont 59 critiques et trois zero-days, deux déjà exploitées. Microsoft lie cette hausse à la découverte de failles assistée par IA."
authors:
  - "gabin"
---

Le mardi 14 juillet 2026, Microsoft a corrigé 570 failles de sécurité d'un coup dans son Patch Tuesday mensuel, selon BleepingComputer et Krebs on Security, le jour même. BleepingComputer en comptait 59 critiques, et trois zero-days dont deux déjà exploitées. C'est un record pour 2026 : près de trois fois le précédent, établi en juin.

![CVE Microsoft publiées le jour de chaque Patch Tuesday de 2026](patch-tuesday-2026.png)

Le guide de Microsoft liste 571 CVE publiées ce jour-là, contre 570 dans les décomptes de la presse.

## Trois zero-days, dont deux exploitées

Les deux failles exploitées avant la sortie du correctif sont CVE-2026-56155, une élévation de privilèges dans Active Directory Federation Services (AD FS) qui donne des droits administrateur, et CVE-2026-56164, dans SharePoint Server, exploitable à distance sans authentification. Microsoft crédite son équipe DART pour CVE-2026-56155, et Genwei Jiang (Google Cloud FLARE OTF), Jayson Frost (Mandiant) ainsi qu'un chercheur anonyme pour CVE-2026-56164. Les deux failles ont été ajoutées le jour même au catalogue KEV de la CISA, avec une échéance au 17 juillet pour SharePoint. La troisième, CVE-2026-50661, contourne BitLocker mais exige un accès physique à la machine ; divulguée publiquement, elle n'était pas exploitée selon Microsoft.

## Microsoft pointe la découverte assistée par IA

Dans un billet du 9 juillet, Pavan Davuluri, vice-président de Windows, prévenait que les clients verraient « un volume plus élevé de mises à jour de sécurité dans chaque publication ». Microsoft déploie MDASH, un harnais de plusieurs modèles d'IA, dont des modèles tiers, qui scanne les binaires critiques de Windows et écarte les faux positifs. L'éditeur présente cette hausse comme le signe que les défenseurs trouvent des failles plus vite que les attaquants.

## Ce qu'il faut faire

- Appliquer les mises à jour de juillet, en priorité sur les machines exposées.
- Traiter en urgence CVE-2026-56155 et CVE-2026-56164 ; pour SharePoint, Microsoft recommande d'activer AMSI avec l'analyse des requêtes en mode complet.
- Surveiller les élévations de privilèges, catégorie la plus nombreuse du lot (environ 250 failles).

Le mouvement dépasse Microsoft : selon Ivanti, cité par Krebs on Security, Adobe a annoncé passer à deux bulletins de sécurité par mois, en invoquant lui aussi l'IA.

## Sources

- [Document CVRF « July 2026 Security Updates » du MSRC](https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/2026-Jul) et [notes de version de juillet 2026](https://msrc.microsoft.com/update-guide/releaseNote/2026-Jul)
- [Billet de Pavan Davuluri, Windows Experience Blog, 9 juillet 2026](https://blogs.windows.com/windowsexperience/2026/07/09/evolving-windows-vulnerability-management-to-meet-the-speed-of-ai-powered-discovery/)
- [Blog MSRC : mises à jour de sécurité de juillet 2026](https://www.microsoft.com/en-us/msrc/blog/2026/07/202607-security-update)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [BleepingComputer, 14 juillet 2026](https://www.bleepingcomputer.com/news/microsoft/microsoft-july-2026-patch-tuesday-fixes-massive-570-flaws-3-zero-days/)
- [Krebs on Security, 14 juillet 2026](https://krebsonsecurity.com/2026/07/microsoft-patches-a-record-570-security-flaws/)
