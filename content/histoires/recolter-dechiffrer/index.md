---
title: "« Récolter maintenant, déchiffrer plus tard » : la NSA alerte sur le post-quantique"
coverTitle: "Alerte post-quantique"
coverKicker: "NSA · 2 décembre 2026"
date: 2026-12-02
showHero: false
tags: ["NSA", "Cryptographie post-quantique", "Chiffrement", "NIST", "IA"]
summary: "Le 2 décembre 2026, la NSA appelle à accélérer immédiatement la transition vers la cryptographie post-quantique : des adversaires stockent déjà des données chiffrées pour les déchiffrer plus tard, et des entreprises d'IA ont divulgué des découvertes affectant certains systèmes cryptographiques en usage."
authors:
  - "gabin"
---

Le 2 décembre 2026, la NSA a appelé les propriétaires et exploitants de systèmes de sécurité nationale américains à accélérer immédiatement leur transition vers la cryptographie post-quantique. Deux motifs : des adversaires collectent déjà des informations chiffrées pour les déchiffrer plus tard ; et des entreprises américaines d'IA de pointe ont divulgué des découvertes affectant certains systèmes cryptographiques en usage.

![Extrait du communiqué de la NSA du 2 décembre 2026](alerte-nsa.png)
*Extrait du [communiqué de la NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) du 2 décembre 2026.*

## Récolter puis déchiffrer

Ce scénario a un nom : « récolter maintenant, déchiffrer plus tard ». Il est déjà écrit noir sur blanc dans le décret EO 14412 du 22 juin 2026, qui redoute des adversaires collectant des informations aujourd'hui pour les déchiffrer une fois des ordinateurs quantiques à grande échelle opérationnels. Concrètement, un adversaire enregistre des flux chiffrés — VPN, échanges web — et les archive sans pouvoir les lire. Le jour où une capacité de cryptanalyse casse le chiffrement utilisé, des années de communications confidentielles sont exposées d'un coup. Plus une donnée doit rester secrète longtemps, plus elle est exposée.

![Schéma en quatre étapes : de la collecte de flux chiffrés au déchiffrement rétroactif](mecanisme.png)

## Ce que demande la NSA

Le même jour, la NSA, l'ONCD (bureau du directeur national de la cyber) et la CISA publiaient une déclaration conjointe : les avancées récentes de l'IA ne constituent pas, à leurs yeux, une menace immédiate et généralisée, mais il faut moderniser sans attendre. Côté NSA, les priorités : la suite d'algorithmes CNSA 2.0, l'inventaire des dépendances cryptographiques, et les signatures de firmware et racines de confiance matérielles, difficiles à mettre à jour après l'achat. Un avis technique associé, « Immediate Actions to Push Toward Post-Quantum », liste les premières actions : inventorier, évaluer le risque, trier et mettre en œuvre.

## Ce qu'il faut faire

La parade existe depuis août 2024 : le NIST a finalisé trois standards post-quantiques, FIPS 203 (ML-KEM) pour l'échange de clés, FIPS 204 (ML-DSA) et FIPS 205 (SLH-DSA) pour les signatures. Concrètement : repérer les algorithmes vulnérables, commencer par les données à longue confidentialité et les équipements difficiles à mettre à jour, et exiger la crypto-agilité — pouvoir changer d'algorithme — dans les prochains achats.

## Sources

- [Communiqué de la NSA, 2 décembre 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [Déclaration conjointe ONCD, NSA et CISA, 2 décembre 2026](https://www.whitehouse.gov/briefings-statements/2026/12/joint-statement-on-recent-advances-in-cryptographic-and-cybersecurity-capabilities/)
- [Executive Order 14412, 22 juin 2026](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [NIST : premiers standards post-quantiques finalisés, 13 août 2024](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
