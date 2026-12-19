---
title: "Entra ID : des « actor tokens » permettaient de prendre la main sur n'importe quel tenant"
coverTitle: "Actor tokens"
coverKicker: "Entra ID · CVE-2025-55241"
date: 2025-09-17
showHero: False
tags: ["Entra ID", "Microsoft", "CVE", "Azure", "Identité"]
summary: "Le 17 septembre, le chercheur Dirk-jan Mollema révèle qu'avec un jeton interne de Microsoft et un défaut de l'API Azure AD Graph, il pouvait s'identifier comme administrateur global dans n'importe quel tenant Entra ID. Corrigée dès juillet, la faille CVE-2025-55241 est notée 10 sur 10 par Microsoft, qui n'a détecté aucune exploitation."
authors:
    - "gabin"
---

Le 17 septembre, le chercheur Dirk-jan Mollema révèle une faille signalée à Microsoft dès le 14 juillet : avec un jeton demandé dans son propre tenant de laboratoire, il pouvait s'authentifier comme n'importe quel utilisateur, y compris administrateur global, dans n'importe quel autre tenant Entra ID (il n'a pas pu tester les clouds nationaux). Microsoft a déployé un correctif le 17 juillet et n'a détecté aucune exploitation. La faille, CVE-2025-55241, est notée 10 sur 10 par Microsoft (9,8 de son côté pour le NVD).

![La chaîne d'attaque en six étapes, du tenant de laboratoire au tenant victime](chaine-attaque.png)

## Deux défauts combinés

La faille combine deux problèmes. D'abord des « actor tokens », des jetons d'usurpation non documentés que Microsoft utilise en interne pour faire communiquer ses services. Selon l'analyse de Mollema, ils sont valables exactement 24 heures, ne peuvent pas être révoqués, échappent aux politiques d'accès conditionnel et ne génèrent aucun journal. Ensuite, l'API Azure AD Graph, une ancienne interface de gestion d'Entra ID, ne vérifiait pas le tenant d'origine du jeton : le jeton d'usurpation est un JWT non signé et l'API ne contrôle que l'identifiant de l'utilisateur usurpé.

## Une attaque presque invisible

Demander ces jetons ne laisse aucun journal, et l'API Azure AD Graph ne journalise pas ses appels : lire les données du tenant — utilisateurs, groupes, politiques d'accès conditionnel, clés BitLocker synchronisées — ne laissait aucune trace. Seules les modifications généraient des journaux d'audit, mais au nom d'un administrateur légitime. Il fournit une requête de détection : ces journaux affichent le compte usurpé mais le nom d'affichage du service, par exemple « Office 365 Exchange Online ».

## Ce qu'il faut faire

- Rien à installer : le correctif est déployé côté Microsoft, qui indique qu'aucune action n'est requise des clients.
- Relire les journaux d'audit de la période avec la requête KQL fournie par le chercheur.
- Préférer Microsoft Graph, le successeur de l'API Azure AD Graph, qui journalise les appels.

Microsoft publie des CVE pour les failles critiques de ses services cloud depuis 2024, même sans action du client. Reste une question posée par le chercheur : combien de services internes utilisent encore ces jetons sans que Microsoft le documente ?

## Sources

- [Blog de Dirk-jan Mollema, 17 septembre 2025](https://dirkjanm.io/obtaining-global-admin-in-every-entra-id-tenant-with-actor-tokens/)
- [Avis MSRC CVE-2025-55241](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-55241)
- [Fiche NVD CVE-2025-55241](https://nvd.nist.gov/vuln/detail/CVE-2025-55241)
- [MSRC : « Toward greater transparency: Unveiling Cloud Service CVEs », juin 2024](https://aka.ms/MSRC-Cloud-CVEs)
