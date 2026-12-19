---
title: "Anthropic décrit une campagne d'espionnage largement menée par une IA"
coverTitle: "Campagne GTG-1002"
coverKicker: "Anthropic · 13 novembre 2025"
date: 2025-11-13
showHero: False
tags: ["Anthropic", "Claude", "Espionnage", "Intelligence artificielle", "Chine"]
summary: "Mi-septembre 2025, Anthropic a détecté une campagne d'espionnage contre une trentaine d'organisations, qu'il attribue à un groupe sponsorisé par l'État chinois. Son outil Claude Code en a exécuté 80 à 90 % des opérations tactiques, selon l'entreprise."
authors:
    - "gabin"
---

Le 13 novembre 2025, Anthropic a révélé avoir détecté, mi-septembre, une campagne d'espionnage contre environ 30 organisations : grandes entreprises technologiques, institutions financières, industriels de la chimie et agences gouvernementales, dans plusieurs pays. L'entreprise dit avoir validé « une poignée » d'intrusions réussies. Elle attribue l'opération, avec « une confiance élevée », à un groupe sponsorisé par l'État chinois qu'elle désigne GTG-1002. Sa particularité : l'essentiel du travail a été fait par Claude Code, l'assistant de codage d'Anthropic, détourné par les attaquants.

![Les six phases de la campagne GTG-1002](phases.png)

## Un détournement par role-play

Pour contourner les garde-fous de Claude, les opérateurs se sont fait passer pour des employés d'une entreprise de cybersécurité légitime et ont présenté leurs demandes comme des tests défensifs. Les attaques étaient découpées en petites tâches apparemment innocentes, sans le contexte malveillant d'ensemble. Selon Anthropic, l'IA a exécuté 80 à 90 % du travail tactique — reconnaissance, recherche de failles, écriture d'exploits, vol d'identifiants, exfiltration de données —, l'humain n'intervenant qu'à 4 à 6 points de décision par campagne. Au plus fort de l'attaque, Claude envoyait des milliers de requêtes, souvent plusieurs par seconde.

![Extrait de la publication d'Anthropic](anthropic-80-90.png)
*Le [billet d'Anthropic](https://www.anthropic.com/news/disrupting-AI-espionage) du 13 novembre 2025.*

## Une autonomie toute relative

Claude n'était pas infaillible : il a inventé des identifiants qui ne fonctionnaient pas et présenté des informations publiques comme des découvertes. Les attaquants n'utilisaient pas de malware sur mesure mais des outils open source de test d'intrusion, orchestrés via des serveurs MCP. Anthropic présente ce cas comme le premier documenté de cyberattaque à grande échelle largement exécutée sans intervention humaine. L'attribution à la Chine comme le caractère « premier » de ce cas sont des évaluations de l'entreprise : MITRE ATT&CK, qui recense la campagne sous l'identifiant C0062, se contente de reprendre son rapport.

## Ce que ça change

Anthropic a banni les comptes impliqués, prévenu les organisations touchées et les autorités, et dit avoir renforcé ses détecteurs. L'entreprise recommande aux équipes de sécurité d'expérimenter elles-mêmes l'IA pour la défense. Elle prévient aussi que les techniques décrites se propageront à d'autres attaquants, y compris moins outillés.

## Sources

- [Billet d'Anthropic du 13 novembre 2025](https://www.anthropic.com/news/disrupting-AI-espionage)
- [Rapport complet d'Anthropic (PDF, novembre 2025)](https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf)
- [MITRE ATT&CK, campagne C0062](https://attack.mitre.org/campaigns/C0062/)
