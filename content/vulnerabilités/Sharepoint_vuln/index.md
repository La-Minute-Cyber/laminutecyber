---
title: "ToolShell : la faille SharePoint exploitée par des groupes chinois"
coverTitle: "ToolShell"
coverKicker: "CVE-2025-53770"
date: 2025-07-24
showHero: false
tags: ["SharePoint", "Microsoft", "CVE", "Zero-day"]
summary: "CVE-2025-53770 permet de prendre la main sur un serveur SharePoint on-premise sans s'authentifier. Exploitée depuis début juillet, elle sert aussi à voler les clés qui permettent de revenir après le correctif."
authors:
  - "lucas"
---

Microsoft a confirmé le 22 juillet que des serveurs SharePoint exposés sur Internet sont attaqués depuis au moins le 7 juillet. Deux groupes étatiques chinois, Linen Typhoon et Violet Typhoon, sont à l'origine d'une partie des attaques, ainsi qu'un troisième groupe basé en Chine, Storm-2603, qui s'en sert pour déployer le rançongiciel Warlock. Seules les versions installées sur site sont touchées : SharePoint Online (Microsoft 365) ne l'est pas.

## Ce qui s'est passé

Le Patch Tuesday de juillet avait corrigé deux failles, CVE-2025-49704 et CVE-2025-49706, qu'on peut enchaîner pour exécuter du code sans authentification (la chaîne « ToolShell »). Les correctifs étaient incomplets. Les attaquants ont trouvé des contournements, enregistrés sous CVE-2025-53770 (désérialisation, notée 9,8) et CVE-2025-53771, avant que de nouveaux correctifs sortent les 20 et 21 juillet.

Une fois sur le serveur, les attaquants déposent un fichier `spinstall0.aspx` qui récupère la `MachineKey` d'ASP.NET. Avec ces clés, ils peuvent fabriquer des requêtes valides et exécuter du code même après l'installation du correctif. C'est pour ça qu'il ne suffit pas de mettre à jour.

## Ce qu'il faut faire

1. Installer les correctifs : KB5002768 (Subscription Edition), KB5002754 (2019), KB5002760 (2016). SharePoint 2010 et 2013 ne sont plus supportés et ne seront pas corrigés : ils doivent être coupés d'Internet.
2. Faire tourner les clés `MachineKey` d'ASP.NET, puis redémarrer IIS.
3. Activer l'intégration AMSI de SharePoint avec un antivirus, comme le recommande Microsoft.
4. Chercher des traces de compromission : la présence de `spinstall0.aspx` dans le dossier `LAYOUTS`, des requêtes `POST` vers `/_layouts/15/ToolPane.aspx` dans les logs IIS, ou un processus `w3wp.exe` qui lance `cmd.exe` ou `powershell.exe`.

Si un de ces indices est présent, le serveur est à traiter comme compromis : l'attaquant a pu rebondir vers l'Active Directory et les documents hébergés.

## Sources

- [Analyse de Microsoft Threat Intelligence](https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/)
- [Recommandations de Microsoft (MSRC)](https://www.microsoft.com/msrc/blog/2025/07/customer-guidance-for-sharepoint-vulnerability-cve-2025-53770)
- [Alerte CERTFR-2025-ALE-010](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2025-ALE-010/)
