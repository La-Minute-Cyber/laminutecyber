---
title: "La porte dérobée de xz, deux ans après : trouvée par hasard, le même schéma se répète"
coverTitle: "XZ, deux ans après"
coverKicker: "CVE-2024-3094"
date: 2026-04-02
showHero: False
tags: ["XZ", "Supply chain", "CVE-2024-3094", "SSH", "Open source"]
summary: "Le 29 mars 2024, Andres Freund révélait par hasard une porte dérobée dans xz 5.6.0 et 5.6.1 (CVE-2024-3094, notée 10/10). Deux ans plus tard, Trivy puis axios sont compromis en mars 2026 : la confiance accordée aux mainteneurs reste le maillon faible."
authors:
    - "gabin"
---

Le 29 mars 2024, Andres Freund, développeur PostgreSQL, révèle sur oss-security une porte dérobée dans xz 5.6.0 et 5.6.1 (CVE-2024-3094, notée 10 sur 10), trouvée par hasard via des connexions SSH lentes. Deux ans plus tard, en mars 2026, Trivy puis axios sont compromis : le maillon faible n'a pas changé.

![Chronologie de la porte dérobée de xz aux compromissions de mars 2026](chronologie.png)

## Trouvée par hasard

Le code malveillant est caché dans des fichiers de test du dépôt ; une partie de l'injection n'existe que dans les tarballs publiés, et tout s'active à la compilation de liblzma. OpenSSH n'utilise pas liblzma directement, mais Debian et d'autres distributions le patchent pour systemd, qui dépend de lzma : c'est sshd qui est visé. La CISA recommande de revenir à xz 5.4.6 ; aucun RHEL n'est affecté, selon Red Hat.

![Message d'Andres Freund sur oss-security](oss-security.png)
*Le [message du 29 mars 2024](https://www.openwall.com/lists/oss-security/2024/03/29/4) sur oss-security.*

## Deux ans de patience

L'historique du dépôt compte 452 commits attribués à « Jia Tan » entre janvier 2022 et mars 2024 ; le fichier AUTHORS de la version 5.6.1 le présente comme co-mainteneur. Freund penche pour une implication directe plutôt qu'une compromission de son système.

## Le même schéma, deux ans plus tard

Le 19 mars 2026, des identifiants compromis servent à publier un Trivy v0.69.4 malveillant et à forcer 76 des 77 tags de trivy-action. Le 31 mars, pendant environ trois heures, les versions 1.14.1 et 0.30.4 d'axios — plus de 100 millions de téléchargements hebdomadaires — embarquent plain-crypto-js, qui installe une porte dérobée sur Windows, macOS et Linux via un compte de mainteneur compromis. Google attribue l'attaque à UNC1069, lié à la Corée du Nord, distinct de TeamPCP (UNC6780), qui a touché Trivy, Checkmarx et LiteLLM.

## Ce qu'il faut faire

- Vérifier ses dépendances : xz 5.6.0/5.6.1, Trivy 0.69.4 à 0.69.6, axios 1.14.1/0.30.4 et plain-crypto-js dans les lockfiles.
- Épingler des versions saines, purger les caches et tourner les identifiants des machines concernées.

xz doit sa découverte au hasard : une demi-seconde de latence. Rien ne garantit qu'un prochain cas le soit aussi vite.

## Sources

- [Message d'Andres Freund sur oss-security, 29 mars 2024](https://www.openwall.com/lists/oss-security/2024/03/29/4)
- [NVD : CVE-2024-3094](https://nvd.nist.gov/vuln/detail/CVE-2024-3094)
- [Alerte de la CISA du 29 mars 2024](https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094)
- [Red Hat : alerte pour Fedora 40 et Rawhide, 29 mars 2024](https://www.redhat.com/en/blog/urgent-security-alert-fedora-41-and-rawhide-users)
- [Dépôt tukaani-project/xz (historique des commits, fichier AUTHORS de v5.6.1)](https://github.com/tukaani-project/xz)
- [Avis Aqua Security GHSA-69fq-xp46-6x23 (Trivy, CVE-2026-33634), 24 mars 2026](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)
- [Catalogue KEV de la CISA (entrée CVE-2026-33634, ajoutée le 26 mars 2026)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Google Threat Intelligence Group : compromission d'axios, 31 mars 2026](https://cloud.google.com/blog/topics/threat-intelligence/north-korea-threat-actor-targets-axios-npm-package)
