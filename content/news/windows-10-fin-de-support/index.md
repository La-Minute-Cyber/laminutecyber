---
title: "Windows 10 : fin du support le 14 octobre 2025"
coverTitle: "Windows 10"
coverKicker: "Microsoft · 14 octobre 2025"
date: 2025-10-14
showHero: False
tags: ["Windows 10", "Microsoft", "Fin de support", "ESU", "CERT-FR"]
summary: "Depuis le 14 octobre 2025, Windows 10 ne reçoit plus de correctifs de sécurité de Microsoft. Migrer vers Windows 11, s'inscrire au programme ESU ou isoler la machine : les options pour les PC restés sous Windows 10."
authors:
    - "gabin"
---

Le 14 octobre 2025, Microsoft a arrêté le support de Windows 10, dix ans après sa sortie. Le système continue de fonctionner, mais ne reçoit plus de correctifs de sécurité : une faille découverte désormais ne sera pas corrigée. Dans un bulletin d'avril, le CERT-FR qualifiait ce risque de « majeur », « possiblement aggravé par la connexion à Internet ».

![Chronologie de Windows 10, de sa sortie à la fin du programme ESU](chronologie.png)

## Un parc encore sous Windows 10

En avril 2025, le CERT-FR constatait que 68 % des postes de travail des organismes utilisateurs de son service ADS tournaient encore sous une version antérieure à Windows 11. Ce chiffre ne couvre que ce périmètre, pas tous les PC français, mais il donne la mesure du parc à migrer.

![Extrait du bulletin du CERT-FR sur les postes encore sous Windows 10](bulletin-certfr.png)
*Le [bulletin CERTFR-2025-ACT-017](https://cert.ssi.gouv.fr/actualite/CERTFR-2025-ACT-017/) du CERT-FR, publié le 23 avril 2025.*

## Ce qu'il faut faire

- **Migrer vers Windows 11**, gratuitement via Windows Update si le PC est éligible : processeur 64 bits compatible, 4 Go de mémoire, module TPM 2.0, firmware UEFI avec Secure Boot. Pour un PC trop ancien, il faut un appareil neuf.
- **S'inscrire au programme ESU** pour continuer à recevoir les correctifs de sécurité, sur des PC en version 22H2. Particuliers de l'Espace économique européen : gratuit en restant connecté avec un compte Microsoft, ou achat unique de 30 $, licence utilisable sur jusqu'à 10 appareils. Organisations : 61 $ par poste la première année, un prix qui double chaque année, trois ans maximum. L'ESU ne comprend ni nouveautés ni support technique.
- **Isoler la machine** du reste du système d'information si aucune migration n'est possible : c'est la mesure compensatoire recommandée par le CERT-FR.

Les versions LTSC de Windows 10, à cycle de vie propre, ne sont pas concernées. Pour les autres, le programme ESU grand public court jusqu'au 12 octobre 2027 selon Microsoft : passé cette date, plus aucun correctif ne sera disponible.

## Sources

- [Microsoft : cycle de vie de Windows 10](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro)
- [Microsoft : fin de support de Windows 10](https://www.microsoft.com/en-us/windows/end-of-support)
- [CERT-FR : bulletin CERTFR-2025-ACT-017](https://cert.ssi.gouv.fr/actualite/CERTFR-2025-ACT-017/)
- [Microsoft : programme ESU](https://learn.microsoft.com/en-us/windows/whats-new/extended-security-updates)
- [Microsoft : ESU grand public](https://www.microsoft.com/fr-fr/windows/extended-security-updates)
- [Microsoft : configuration requise pour Windows 11](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements)
