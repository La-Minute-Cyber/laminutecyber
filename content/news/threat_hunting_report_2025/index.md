---
title: "Threat Hunting Report 2025 de CrowdStrike : moins de malwares, plus d'identités volées"
coverTitle: "Threat Hunting 2025"
coverKicker: "CrowdStrike"
date: 2025-08-05
showHero: true
tags: ["CrowdStrike", "Threat intelligence", "Cloud", "Vishing"]
summary: "Le rapport annuel des chasseurs de menaces de CrowdStrike, qui couvre juillet 2024 à juin 2025, décrit des intrusions qui se passent de plus en plus de logiciels malveillants et visent le cloud et les identités."
authors:
  - "lucas"
---

CrowdStrike a publié le 4 août son Threat Hunting Report 2025. Il s'appuie sur les intrusions observées par son équipe de chasse aux menaces, OverWatch, entre juillet 2024 et juin 2025. Comme tout rapport d'éditeur, il reflète d'abord ce que voient ses clients, mais les tendances recoupent celles d'autres acteurs.

## Les chiffres principaux

- Les intrusions menées « à la main » par des attaquants ont augmenté de 27 % sur un an, et 81 % d'entre elles n'ont utilisé aucun logiciel malveillant : identifiants volés et outils légitimes suffisent.
- Les intrusions dans le cloud au premier semestre 2025 dépassent de 136 % celles de toute l'année 2024. Celles attribuées à des groupes liés à la Chine progressent de 40 % sur un an.
- Le vishing (hameçonnage par téléphone) est en passe de doubler par rapport à l'année précédente.

![Attaques de vishing observées par mois](vishing.png)
*Attaques de vishing observées par mois, de janvier 2024 à juin 2025. Source : CrowdStrike.*

## Deux groupes en vedette

**Scattered Spider** illustre la vitesse de ces attaques : un appel au support pour faire réinitialiser un mot de passe et un MFA, puis l'accès à Microsoft 365, à SharePoint et à l'annuaire Entra ID en quelques minutes.

![Chronologie d'une attaque de Scattered Spider](scattered_spider.png)
*Chronologie d'une intrusion de Scattered Spider. Source : CrowdStrike.*

**FAMOUS CHOLLIMA**, lié à la Corée du Nord, a infiltré plus de 320 entreprises en douze mois (+220 %), en faisant embaucher ses membres comme développeurs à distance. L'IA générative sert à chaque étape : CV, entretiens vidéo avec deepfake en temps réel, puis le travail lui-même.

## Ce qu'il faut en retenir

Quand 8 intrusions sur 10 n'utilisent pas de malware, la détection par signature ne suffit plus. Les priorités deviennent la protection des identités (MFA résistant au phishing, procédures de réinitialisation qui ne reposent pas sur un simple appel), la surveillance des consoles cloud et la vérification des recrutements à distance.

![Techniques MITRE ATT&CK observées](heatmap_MITRE.png)
*Techniques MITRE ATT&CK observées dans les intrusions. Source : CrowdStrike.*

## Sources

- [Threat Hunting Report 2025 (CrowdStrike)](https://www.crowdstrike.com/fr-fr/resources/reports/threat-hunting-report/)
- [Synthèse sur le blog de CrowdStrike](https://www.crowdstrike.com/en-us/blog/crowdstrike-2025-threat-hunting-report-ai-weapon-target/)
