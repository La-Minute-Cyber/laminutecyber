---
title: "IA offensive : le CERT-FR alerte sur des compromissions de masse et demande d'appliquer les mesures de base"
coverTitle: "IA offensive"
coverKicker: "CERTFR-2026-CTI-011"
date: 2026-12-21
showHero: False
tags: ["CERT-FR", "ANSSI", "Intelligence artificielle", "IA agentique", "NemesIIS", "Recommandations"]
summary: "Le 21 décembre, le C4 (ANSSI, COMCYBER, DGA, DGSE, DGSI) a publié un rapport sur les « environnements agentiques offensifs », des plateformes d'intrusion automatisée par IA qui accélèrent les compromissions de masse en 2026. Il appelle à appliquer immédiatement six mesures de base."
authors:
    - "gabin"
---

Le 21 décembre, le CERT-FR a publié un rapport sur les « environnements agentiques offensifs » (EAO), au nom du Centre de coordination des crises cyber (C4) qui réunit l'ANSSI, le COMCYBER, la DGA, la DGSE et la DGSI. Le C4 a connaissance de plusieurs incidents en France, dans différents secteurs, liés à des outils d'attaque exploitant l'intelligence artificielle. Il observe en 2026, en France comme ailleurs, une hausse des compromissions de masse facilitées par ces outils.

## Des attaques complètes, à la portée de non-experts

Les EAO sont des plateformes de tests d'intrusion automatisée reposant sur l'IA agentique. Le rapport cite Artex, Cairn, PentAGI et Cyberstrike, qui mettent ces attaques à la portée de non-experts. Diffusées depuis le premier semestre 2026 et adoptées par des acteurs légitimes, elles ont aussi été détournées par des attaquants. Elles combinent modèles de raisonnement, outils offensifs et mémoire partagée pour mener une attaque de bout en bout, à moindre coût.

![Les étapes d'une attaque menée par un environnement agentique offensif](eao.png)

Autre constat : le délai entre un correctif et les premières tentatives d'exploitation se réduit souvent à quelques heures. Pour NemesIIS (CVE-2026-142748), une faille de .NET Framework exploitable sur les serveurs IIS, corrigée le 8 décembre à 19 h, le C4 a observé des tentatives dès 8 h 30 le lendemain. « De tels délais d'exploitation ne permettent pas à ce jour de parer efficacement à ces attaques », écrit-il.

![Extrait de la page du rapport CERTFR-2026-CTI-011](rapport-certfr.png)
*La [page du rapport](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/) sur le site du CERT-FR.*

## Les six mesures demandées

Le C4 appelle à appliquer immédiatement :

- pouvoir isoler sans délai d'Internet tout système d'information ;
- réagir plus vite aux failles critiques, en suivant les alertes du CERT-FR ;
- retirer ou protéger (VPN, filtrage) toute exposition non indispensable : équipements industriels, interfaces d'administration, accès à distance, bases de données ;
- limiter le nombre d'accès et le volume d'actions des utilisateurs, et si possible les restreindre hors des heures ouvrées et des zones géographiques de l'organisation ;
- mettre en place l'authentification multifacteur ;
- surveiller les flux réseau et les journaux pour repérer des activités inhabituelles.

Il demande aussi de préparer, dans les plans de continuité d'activité, des coupures qui pourraient devenir indispensables. Pour repérer une attaque en cours, l'enchaînement extrêmement rapide des actions est selon lui l'un des marqueurs les plus pertinents.

## Sources

- [CERT-FR : rapport CERTFR-2026-CTI-011 (PDF)](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf)
- [CERT-FR : page du rapport](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/)
- [Microsoft : CVE-2026-142748 (NemesIIS)](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)
- [CERT-FR : retour d'expérience sur les violations de données applicatives, CERTFR-2026-CTI-008 (PDF)](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-008.pdf)
