---
title: "React2Shell : une faille critique dans React exploitée en quelques heures"
coverTitle: "React2Shell"
coverKicker: "CVE-2025-55182"
date: 2025-12-03
showHero: False
tags: ["React", "Next.js", "RCE", "CVE", "CISA"]
summary: "Une exécution de code à distance sans authentification, notée 10/10, dans les React Server Components. Divulguée le 3 décembre, elle était exploitée en quelques heures, d'abord par des groupes liés à la Chine, puis par des mineurs de cryptomonnaie."
authors:
    - "gabin"
---

Le 3 décembre, l'équipe React divulgue CVE-2025-55182, une exécution de code à distance sans authentification dans les React Server Components, notée 10 sur 10. Signalée le 29 novembre par le chercheur Lachlan Davidson, elle touche les paquets `react-server-dom-webpack`, `react-server-dom-parcel` et `react-server-dom-turbopack` en versions 19.0 à 19.2.0, ainsi que les frameworks qui les embarquent (Next.js…).

![Chronologie de la divulgation et de l'exploitation de React2Shell](chronologie.png)

## Ce qui ne va pas

La faille est une désérialisation non sûre des payloads HTTP envoyés aux endpoints de Server Function. Une seule requête forgée suffit à exécuter du code avec les privilèges du processus serveur. Une application est vulnérable même sans Server Function déclarée, du seul fait qu'elle prenne en charge les React Server Components. Le React purement côté client n'est pas concerné.

## Une exploitation en quelques heures

AWS observe des tentatives d'exploitation « dans les heures » suivant la divulgation, liées à des groupes chinois (Earth Lamia, Jackpot Panda). Cloudflare enregistre 582 millions de requêtes malveillantes en huit jours, jusqu'à 12,7 millions en une seule heure. Le 5 décembre, la CISA ajoute la faille à son catalogue des vulnérabilités exploitées (KEV), avec une échéance au 12 décembre pour les agences fédérales américaines. Google documente ensuite le déploiement de backdoors (MINOCAT, SNOWLIGHT, HISONIC, COMPOOD), de tunnelers et de mineurs XMRig, par des acteurs chinois et iraniens.

## Ce qu'il faut faire

- Mettre à jour `react-server-dom-webpack`, `react-server-dom-parcel` et `react-server-dom-turbopack` vers **19.0.1, 19.1.2 ou 19.2.1** au minimum. Pour Next.js, appliquer les versions patchées listées par React.
- Monter jusqu'à 19.2.3 pour couvrir trois failles divulguées dans la foulée : une exposition de code source (CVE-2025-55183) et deux dénis de service (CVE-2025-55184 et CVE-2025-67779).
- Rechercher des signes de compromission sur les instances exposées, comme le recommande la CISA : patcher n'efface pas ce qui s'est passé avant.

La vitesse d'intégration des PoC publics par des attaquants de tous niveaux est le vrai enseignement de cette faille : deux jours entre la divulgation et les premiers mineurs de cryptomonnaie.

## Sources

- [Blog React : avis de sécurité du 3 décembre 2025](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components)
- [react2shell.com : site du chercheur Lachlan Davidson](https://react2shell.com/)
- [NVD : CVE-2025-55182](https://nvd.nist.gov/vuln/detail/CVE-2025-55182)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-55182)
- [AWS : groupes chinois exploitant React2Shell](https://aws.amazon.com/blogs/security/china-nexus-cyber-threat-groups-rapidly-exploit-react2shell-vulnerability-cve-2025-55182/)
- [Cloudflare : brief sur l'exploitation de React2Shell](https://blog.cloudflare.com/react2shell-rsc-vulnerabilities-exploitation-threat-brief/)
- [Google Cloud / GTIG : acteurs exploitant React2Shell](https://cloud.google.com/blog/topics/threat-intelligence/threat-actors-exploit-react2shell-cve-2025-55182)
- [GitHub Advisory GHSA-fv66-9v8q-g76r](https://github.com/advisories/GHSA-fv66-9v8q-g76r)
