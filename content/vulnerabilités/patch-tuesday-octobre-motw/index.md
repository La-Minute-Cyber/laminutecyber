---
title: "Patch Tuesday d'octobre : un contournement de Mark of the Web exploité"
coverTitle: "MotW contourné"
coverKicker: "CVE-2026-96951"
date: 2026-10-13
showHero: false
tags: ["Microsoft", "Windows", "Patch Tuesday", "CVE", "Mark of the Web", "CISA"]
summary: "Le 13 octobre 2026, Microsoft a corrigé 1 411 failles selon le décompte de BleepingComputer, dont CVE-2026-96951, un contournement de Mark of the Web dans Windows Shell déjà exploité. La CISA l'a inscrit le jour même à son catalogue KEV."
authors:
  - "gabin"
---

Le 13 octobre, Microsoft a publié son Patch Tuesday d'octobre : 1 411 vulnérabilités corrigées, un record selon le décompte de BleepingComputer. Parmi elles, CVE-2026-96951, une faille de Windows Shell qui permet de contourner Mark of the Web (MotW), le marquage qui signale les fichiers venus d'Internet comme non fiables. Microsoft indique que la faille est activement exploitée ; la CISA l'a inscrite le jour même à son catalogue des vulnérabilités exploitées (KEV).

## Une injection de commande dans Windows Shell

CVE-2026-96951 est une injection de commande (CWE-77) notée 8,8 sur 10 par Microsoft. D'après la FAQ de son avis de sécurité, l'exploiter permet de « contourner les défenses Mark of the Web » — le marquage qui fait normalement apparaître l'avertissement SmartScreen ou le mode Protected View d'Office sur les fichiers téléchargés. Le scénario décrit par l'éditeur : un fichier spécialement conçu, envoyé par e-mail ou messagerie instantanée, que la victime doit être convaincue d'ouvrir.

![Le contournement de Mark of the Web, étape par étape](motw-bypass.png)

![Extrait de l'avis Microsoft MSRC pour CVE-2026-96951](msrc-cve-2026-96951.png)
*L'avis [Microsoft MSRC pour CVE-2026-96951](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-96951) : faille marquée « Exploited: Yes » dès la publication, et FAQ sur le contournement des défenses Mark of the Web.*

## Un Patch Tuesday record, trois zero-days

Soixante-dix failles sont classées critiques dans ce Patch Tuesday. Deux autres zero-days y sont corrigés, rendus publics mais non exploités selon Microsoft : CVE-2026-108398, qui contourne Windows Defender Application Control dans .NET Framework, et CVE-2026-92707, un déni de service dans MessagePack-CSharp. BleepingComputer ne compte que les correctifs publiés le 13 octobre, hors 348 failles corrigées plus tôt dans le mois.

## Ce qu'il faut faire

- Appliquer les mises à jour cumulatives d'octobre 2026 sur Windows 10, Windows 11 et Windows Server ; l'avis Microsoft liste les correctifs par version.
- Déployer en priorité celui de CVE-2026-96951 : faille exploitée et inscrite au catalogue KEV de la CISA.
- En attendant le déploiement, se méfier des pièces jointes inattendues, même lorsqu'aucun avertissement ne s'affiche.

Le 13 octobre marquait aussi la fin de support de Windows 11 24H2 Familiale et Professionnelle et de Windows 10 Enterprise LTSB 2016 : la mise à jour d'octobre est la dernière pour ces éditions.

## Sources

- [Avis Microsoft MSRC pour CVE-2026-96951](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-96951)
- [Fiche CVE-2026-96951 du NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-96951)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [BleepingComputer : « Microsoft October 2026 Patch Tuesday fixes 1,411 flaws, 3 zero-days »](https://www.bleepingcomputer.com/news/microsoft/microsoft-october-2026-patch-tuesday-fixes-1-411-flaws-3-zero-days/)
- Avis MSRC pour [CVE-2026-108398](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-108398) et [CVE-2026-92707](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-92707)
