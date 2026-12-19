---
title: "WordPress : Cybermalveillance alerte sur deux failles critiques enchaînées"
coverTitle: "Failles WordPress"
coverKicker: "Alerte du 23 juillet 2026"
date: 2026-07-23
showHero: False
tags: ["WordPress", "CVE", "RCE", "Injection SQL", "API REST"]
summary: "Le 23 juillet, Cybermalveillance.gouv.fr alerte sur deux failles de WordPress corrigées le 17 juillet. Enchaînées, elles permettent à un attaquant sans compte de prendre le contrôle d'un site. Les versions 6.8.6, 6.9.5 et 7.0.2 corrigent le problème."
authors:
    - "gabin"
---

Le 23 juillet, Cybermalveillance.gouv.fr alerte sur deux failles critiques de WordPress, corrigées six jours plus tôt. Enchaînées, elles permettent de prendre le contrôle d'un site à distance, sans mot de passe : espionnage, vol ou destruction de données. L'agence recommande de mettre à jour immédiatement.

## Deux failles qui s'enchaînent

CVE-2026-60137 est une injection SQL dans le paramètre `author__not_in` de `WP_Query`, présente dès WordPress 6.8. CVE-2026-63030 est une confusion de routes dans l'endpoint batch de l'API REST (`/wp-json/batch/v1`), dès la version 6.9. Selon Rapid7, cette confusion désynchronise la validation et l'exécution des sous-requêtes : combinée à l'injection SQL, elle donne une injection pré-authentification puis une exécution de code — création d'un compte administrateur, puis dépôt d'un plugin malveillant. Aucune des deux failles seule ne suffit. Signalées par TF1T, dtro et haongo pour la première, Adam Kues (Assetnote / Searchlight Cyber) pour la seconde.

![Du correctif du 17 juillet à l'alerte du 23 juillet](chronologie.png)

## Déjà exploitées

Le 21 juillet, la CISA ajoute les deux failles à son catalogue des vulnérabilités exploitées (KEV) ; des preuves de concept publiques apparaissent dès le 22, selon Rapid7. Cloudflare, prévenu avant la publication, avait déployé des règles de filtrage dès le 17 juillet. WordPress a forcé les mises à jour automatiques des sites concernés.

![Alerte de Cybermalveillance.gouv.fr](alerte.png)
*L'[alerte « Failles de sécurité critiques dans WordPress »](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/alertecyber-failles-de-securite-critiques-dans-wordpress-202607), datée du 23 juillet 2026.*

## Ce qu'il faut faire

- Mettre à jour vers **6.8.6**, **6.9.5** ou **7.0.2** selon sa branche (7.1 beta2 pour la beta). Les versions antérieures à 6.8 ne sont pas concernées ; sur 6.8, seule l'injection SQL est présente.
- Vérifier que la mise à jour a bien été appliquée, même avec les mises à jour automatiques activées.
- Si c'est impossible, bloquer l'accès non authentifié à l'API REST, comme le recommande Cybermalveillance.gouv.fr, ou filtrer `/wp-json/batch/v1`.
- Rechercher des signes de compromission (compte administrateur inconnu, plugin inattendu, requêtes anormales sur l'endpoint batch) : patcher n'efface pas une intrusion antérieure.

Six jours entre le correctif et l'alerte, et l'exploitation avait déjà commencé : la course entre attaquants et administrateurs se joue en jours.

## Sources

- [Alerte Cybermalveillance.gouv.fr du 23 juillet 2026](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/alertecyber-failles-de-securite-critiques-dans-wordpress-202607)
- [WordPress 7.0.2 Release, 17 juillet 2026](https://wordpress.org/news/2026/07/wordpress-7-0-2-release/)
- [Avis GitHub GHSA-fpp7-x2x2-2mjf (CVE-2026-60137)](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-fpp7-x2x2-2mjf)
- [Avis GitHub GHSA-ff9f-jf42-662q (CVE-2026-63030)](https://github.com/WordPress/wordpress-develop/security/advisories/GHSA-ff9f-jf42-662q)
- [NVD : CVE-2026-60137](https://nvd.nist.gov/vuln/detail/CVE-2026-60137) et [CVE-2026-63030](https://nvd.nist.gov/vuln/detail/CVE-2026-63030)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Rapid7 : analyse de la chaîne d'exploitation, 17 juillet 2026 (mis à jour le 22 juillet)](https://www.rapid7.com/blog/post/etr-cve-2026-63030-wp2shell-a-critical-remote-code-execution-vulnerability-in-wordpress-core/)
- [Cloudflare : règles de protection déployées le 17 juillet 2026](https://blog.cloudflare.com/wordpress-vulnerabilities/)
