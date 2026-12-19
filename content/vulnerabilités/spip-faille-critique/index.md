---
title: "SPIP : une faille critique activement exploitée déclenche une AlerteCyber"
coverTitle: "Faille SPIP"
coverKicker: "CVE-2026-77806"
date: 2026-08-27
showHero: False
tags: ["SPIP", "CVE", "RCE", "CERT-FR", "AlerteCyber"]
summary: "Le 27 août, Cybermalveillance.gouv.fr déclenche une AlerteCyber pour CVE-2026-77806, une faille critique de SPIP corrigée le 20 août dans la version 4.4.21. Notée 9,8/10, elle permet une exécution de code à distance sans authentification et est déjà exploitée."
authors:
  - "gabin"
---

Le 27 août, Cybermalveillance.gouv.fr déclenche une AlerteCyber, son dispositif d'alerte conjoint avec l'ANSSI, pour une faille critique du CMS SPIP. Celui-ci équipe des dizaines de milliers de sites très divers — associatifs, institutionnels, personnels ou marchands — selon l'éditeur. Corrigée le 20 août dans la version 4.4.21, la faille CVE-2026-77806 permet à un attaquant non authentifié d'exécuter du code à distance. Elle est notée 9,8/10 et déjà exploitée.

![Du correctif du 20 août à l'AlerteCyber du 27 août](chronologie.png)

## Une injection de code via un en-tête HTTP

D'après la fiche CVE, l'attaquant injecte du code via l'en-tête HTTP `X-Spip-Filtre`, mal traité par la fonction `analyse_resultat_skel` du moteur de gabarits. Rapid7, qui a fusionné un module d'exploitation dans Metasploit le 24 août, décrit la chaîne : dans la prévisualisation d'un message de forum, le texte contrôlé atteint le gabarit compilé, et la fonction exécute les filtres listés dans l'en-tête, dont `system`. Aucune action de l'utilisateur n'est requise, et l'écran de sécurité de SPIP ne bloque pas la faille, précise l'éditeur.

![L'AlerteCyber du 27 août 2026](alertecyber.png)
*La page [AlerteCyber « Faille de sécurité critique dans SPIP »](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/alertecyber-faille-de-securite-critique-dans-spip-202608), datée du 27/08/2026.*

## Ce qu'il faut faire

- Mettre à jour vers **SPIP 4.4.21**, ou via spip_loader 8.0.5. L'avis CERT-FR CERTFR-2026-AVI-1063 du 21 août vise les versions antérieures à 4.4.21.
- Contrôler journaux et comptes administrateurs : la faille étant déjà exploitée lors de la publication du correctif, un site resté vulnérable a pu être compromis.
- S'inscrire à la liste d'annonces de SPIP pour recevoir les prochaines alertes de sécurité.

Signalée anonymement via l'ANSSI, selon l'éditeur, la faille a motivé une AlerteCyber, dispositif créé en juillet 2021 qui informe les entreprises, collectivités et associations. Avec une preuve de concept publique, les sites non mis à jour restent exposés.

## Sources

- [Bulletin de sécurité SPIP du 20 août 2026 (sortie de la 4.4.21)](https://blog.spip.net/Mise-a-jour-critique-de-securite-sortie-de-SPIP-4-4-21.html)
- [Avis CERT-FR CERTFR-2026-AVI-1063 du 21 août 2026](https://cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1063/)
- [Fiche CVE-2026-77806 (CVE.org)](https://www.cve.org/CVERecord?id=CVE-2026-77806) et [NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-77806)
- [AlerteCyber du 27 août 2026](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/alertecyber-faille-de-securite-critique-dans-spip-202608) et [communiqué de presse associé](https://www.cybermalveillance.gouv.fr/medias/2026/08/260827_CP-AlerteCyber_SPIP.pdf), Cybermalveillance.gouv.fr
- [Module Metasploit de Rapid7, PR #21790 fusionnée le 24 août 2026](https://github.com/rapid7/metasploit-framework/pull/21790)
- [spip.net, page d'accueil (snapshot Wayback du 26 août 2026)](http://web.archive.org/web/20260826184519/https://www.spip.net/fr)
