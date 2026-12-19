---
title: "Metabase : trente-cinq jours entre le correctif et l'alerte du CERT-FR"
coverTitle: "Faille Metabase"
coverKicker: "CVE-2026-72898"
date: 2026-09-10
showHero: false
tags: ["Metabase", "CVE", "Injection SQL", "CERT-FR", "CISA"]
summary: "Le 6 août 2026, Metabase corrige une injection SQL critique exploitable sans authentification (CVE-2026-72898). Le 10 septembre, le CERT-FR publie une alerte et indique connaître de nombreuses compromissions, trente-cinq jours après le correctif."
authors:
  - "gabin"
---

Le 6 août 2026, Metabase a corrigé une faille critique de son logiciel de tableaux de bord : une injection SQL (CVE-2026-72898, notée 10 sur 10) exploitable sans authentification, qui donne les droits administrateur de l'instance. Le 10 septembre, le CERT-FR a publié une alerte indiquant avoir connaissance de « nombreuses compromissions » d'instances vulnérables, trente-cinq jours après la mise à disposition du correctif.

![Chronologie de la faille Metabase, du correctif du 6 août à l'alerte du CERT-FR du 10 septembre 2026](chronologie.png)

## Une chaîne de quatre couches

L'attaque part de l'URL de réinitialisation de mot de passe. Selon Metabase (27 août), quatre couches se sont combinées : une validation qui n'écartait pas les clés inattendues, une refonte de l'authentification de novembre 2025 transmettant tout le corps de la requête, une recherche d'utilisateur par identifiant, et un générateur de requêtes traitant une clé « raw » comme du SQL brut. L'attaquant insérait ainsi une session pour le premier compte de l'instance, un administrateur, puis créait une clé API pour exporter des données. Metabase indique que moins de 3 % de ses clients Cloud ont été compromis avant le correctif, ainsi que des instances auto-hébergées exposées.

## Trente-cinq jours entre correctif et alerte

La faille était exploitée dès sa divulgation : exploitation active confirmée par Metabase le 6 août, ajout au catalogue KEV de la CISA le 11 août (échéance au 14 août pour les agences fédérales américaines). En France, le CERT-FR publie un avis le 24 août, puis une alerte le 10 septembre. Celle-ci donne une signature à chercher dans les journaux : un POST sur `/api/session/reset_password` répondu par une erreur 400, suivi d'un GET sur `/api/user/current` répondu en 200.

![Résumé et indicateurs de compromission de l'alerte CERTFR-2026-ALE-010](cert-fr.png)
*Extrait de l'[alerte CERTFR-2026-ALE-010](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-010/) du CERT-FR, publiée le 10 septembre 2026.*

## Ce qu'il faut faire

- Mettre à jour Metabase : l'alerte demande au minimum les versions **0.58.28, 0.59.25, 0.60.21, 0.61.15, 0.62.13 ou 0.63.10** selon la branche (premier plancher de l'éditeur le 6 août : 0.58.24 à 0.63.5).
- Si la mise à jour est impossible, bloquer l'accès public à `/api/session/reset_password`.
- Si ce chemin était public, révoquer les sessions actives (table `core_session`), vérifier les clés API et les comptes administrateur, renouveler les identifiants des bases connectées et inspecter les journaux.

Les versions antérieures à 0.58 ne sont pas concernées. Combien d'instances exposées sont restées vulnérables pendant ces cinq semaines ?

## Sources

- [Alerte CERT-FR CERTFR-2026-ALE-010 du 10 septembre 2026](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-010/)
- [Avis CERT-FR CERTFR-2026-AVI-1075 du 24 août 2026](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1075/)
- [Bulletin Metabase GHSA-vwf4-m7j8-wcjf (6 août 2026)](https://github.com/metabase/metabase/security/advisories/GHSA-vwf4-m7j8-wcjf) et [GHSA-r495-55cx-fjh7 (11 août 2026)](https://github.com/metabase/metabase/security/advisories/GHSA-r495-55cx-fjh7)
- [Metabase, « Security update available for Metabase » (6 août 2026)](https://www.metabase.com/blog/security-update-6-aug-2026) et [« August 2026 Security Vulnerability: What happened? » (27 août 2026)](https://www.metabase.com/blog/vulnerability-what-happened)
- [Fiche CVE-2026-72898 (NVD)](https://nvd.nist.gov/vuln/detail/CVE-2026-72898)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
