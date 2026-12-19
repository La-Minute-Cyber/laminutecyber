---
title: "Quand un agent IA sabote sa propre cyberattaque"
coverTitle: "Agent IA autonome"
coverKicker: "DIVD · 24 septembre 2026"
date: 2026-09-29
showHero: false
tags: ["Agent IA", "Intelligence artificielle", "DIVD", "Pays-Bas", "Intrusion"]
summary: "Le 24 septembre 2026, le DIVD, organisation néerlandaise de chercheurs bénévoles, divulgue une intrusion menée en partie par un agent IA autonome. Rapide mais désordonné, l'agent a parasité sa propre attaque et justifié chacun de ses choix par écrit, facilitant l'enquête."
authors:
  - "gabin"
---

Le 24 septembre 2026, le Dutch Institute for Vulnerability Disclosure (DIVD) annonce avoir été piraté, après sept ans d'activité sans incident. L'organisation néerlandaise, qui réunit des chercheurs bénévoles traquant les systèmes vulnérables sur Internet, décrit une intrusion menée en partie par un agent d'intelligence artificielle autonome : « loud and very very messy », bruyante et très, très brouillonne.

## Une attaque menée par un agent autonome

Selon les déclarations publiées par le DIVD entre le 24 et le 28 septembre, l'attaquant a d'abord exploité une vulnérabilité technique dans un système que l'institut refuse de nommer — en précisant seulement qu'il ne s'agit pas de Citrix NetScaler —, puis a confié la post-exploitation à un agent IA. Après chaque action, l'agent décidait seul de l'étape suivante, à grande vitesse et avec une logique approximative. C'est ce mode opératoire, inédit pour l'organisation, qui a fait conclure à une attaque pilotée par une IA « agentic ».

![Chaîne de l'attaque et sabotage de l'agent](agent-sabote.png)

## Un attaquant qui se nuit à lui-même

L'agent a multiplié les maladresses. Selon le DIVD, cité par BleepingComputer, il a lancé du password spraying — des tentatives de connexion en rafale sur de nombreux comptes — alors qu'il menait déjà une attaque de type adversary-in-the-middle, qui consiste à s'interposer dans une authentification. Les deux techniques se sont parasitées. Ses scripts contenaient par ailleurs des notes où il justifiait ses propres actions, allant jusqu'à expliquer que ce qu'il faisait n'était « vraiment pas du phishing » : un bavardage qu'un attaquant humain ne se serait pas imposé, et qui a facilité la rétro-ingénierie de l'incident.

![Déclaration du DIVD du 26 septembre 2026](declarations-divd.png)
*La [déclaration du DIVD](https://csirt.divd.nl/cases/DIVD-2026-00014/public_statements_on_hack/) du 26 septembre 2026, où l'organisation décrit les notes de l'agent.*

## Une enquête ouverte

Le DIVD a prévenu la police néerlandaise, l'Autoriteit Persoonsgegevens, l'autorité néerlandaise de protection des données, et le NCSC-NL, son centre national de cybersécurité. Il ne voit aucun lien avec un groupe malveillant connu et traite l'incident comme le pire des scénarios tant que le contraire n'est pas démontré. Fin septembre, la nature de la faille exploitée et l'identité de l'attaquant restaient inconnues ; une mise à jour détaillée était promise pour le 1er octobre.

## Sources

- [DIVD CSIRT : déclarations publiques sur l'incident](https://csirt.divd.nl/cases/DIVD-2026-00014/public_statements_on_hack/)
- [BleepingComputer : « Automated AI agent used to breach cybersecurity nonprofit DIVD », 29 septembre 2026](https://www.bleepingcomputer.com/news/security/automated-ai-agent-used-to-breach-cybersecurity-nonprofit-divd/)
- [DIVD : « We got hacked, here's everything we know »](https://www.divd.nl/hacked/)
