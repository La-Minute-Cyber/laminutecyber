---
title: "SharePoint : deux failles critiques, nouvelle AlerteCyber"
coverTitle: "Alerte SharePoint"
coverKicker: "CVE-2026-50522 · CVE-2026-58644"
date: 2026-07-28
showHero: false
tags: ["SharePoint", "Microsoft", "CVE", "AlerteCyber", "CERT-FR"]
summary: "Le 28 juillet 2026, Cybermalveillance.gouv.fr déclenche une AlerteCyber pour deux failles critiques de SharePoint, corrigées le 14 juillet et déjà exploitées. Un an après ToolShell, les serveurs sur site sont à nouveau visés."
authors:
  - "gabin"
---

Le 28 juillet 2026, Cybermalveillance.gouv.fr déclenche une nouvelle AlerteCyber, son dispositif d'alerte réservé aux menaces critiques et qualifié conjointement avec l'ANSSI. Elle concerne deux failles de Microsoft SharePoint corrigées le 14 juillet mais déjà exploitées : elles permettent à un attaquant non authentifié d'exécuter du code à distance. Un an après ToolShell, les serveurs SharePoint installés sur site sont à nouveau visés.

![Communiqué de presse de l'AlerteCyber du 28 juillet 2026](communique-alertecyber.png)
*Le [communiqué de presse](https://www.cybermalveillance.gouv.fr/medias/2026/07/260728_CP-AlerteCyber_SharePoint.pdf) publié le 28 juillet 2026.*

## Deux failles notées 9,8 sur 10

CVE-2026-50522 et CVE-2026-58644 sont deux failles de désérialisation de données non fiables, notées 9,8 sur 10 (CVSS 3.1) par Microsoft. Dans son avis du 14 juillet, l'éditeur indiquait que CVE-2026-58644 était déjà activement exploitée. Le 21 juillet, watchTowr déclarait connaître une preuve de concept publique et des attaques actives contre CVE-2026-50522, selon le CERT-FR. La CISA a ajouté les deux failles à son catalogue des vulnérabilités exploitées les 16 et 22 juillet.

![Chronologie entre les correctifs du 14 juillet et l'AlerteCyber du 28 juillet 2026](chronologie.png)

## Un an après ToolShell

Le 21 juillet 2025, le CERT-FR publiait une alerte pour ToolShell (CVE-2025-53770), une faille de SharePoint attribuée alors à des groupes chinois. Un an plus tard, même produit, même recommandation centrale : installer le correctif ne suffit pas en cas de compromission. Le CERT-FR demande de changer les secrets, dont les clés machine ASP.NET du serveur, car leur vol permet à l'attaquant de revenir après la mise à jour.

## Ce qu'il faut faire

Appliquer sans délai les correctifs du 14 juillet sur les versions listées par le CERT-FR : SharePoint Server 2016, 2019 et Subscription Edition. En cas de soupçon de compromission, l'AlerteCyber recommande de changer les mots de passe de tous les comptes utilisés sur les équipements touchés ; le CERT-FR ajoute la rotation des clés machine ASP.NET du serveur.

Reste une question ouverte : combien de serveurs SharePoint ont été compromis avant que les correctifs ne soient appliqués ?

## Sources

- [AlerteCyber : failles de sécurité critiques dans Microsoft SharePoint (cybermalveillance.gouv.fr, 28 juillet 2026)](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/alertecyber-failles-de-securite-critiques-dans-sharepoint-202607)
- [Communiqué de presse du 28 juillet 2026 (PDF)](https://www.cybermalveillance.gouv.fr/medias/2026/07/260728_CP-AlerteCyber_SharePoint.pdf)
- [Alerte CERT-FR CERTFR-2026-ALE-008 du 22 juillet 2026](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-008/)
- Enregistrements CVE (Microsoft) : [CVE-2026-50522](https://www.cve.org/CVERecord?id=CVE-2026-50522) et [CVE-2026-58644](https://www.cve.org/CVERecord?id=CVE-2026-58644)
- [Catalogue des vulnérabilités exploitées (KEV) de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
