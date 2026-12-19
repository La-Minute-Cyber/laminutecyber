---
title: "Oracle E-Business Suite : zero-day exploitée avant le correctif, extorsion au nom de Cl0p"
coverTitle: "Oracle EBS"
coverKicker: "CVE-2025-61882"
date: 2025-10-06
showHero: False
tags: ["Oracle", "E-Business Suite", "Zero-day", "Cl0p", "Extorsion"]
summary: "Une faille critique d'Oracle E-Business Suite, exploitable sans authentification, a servi dès août à voler des données, avant une campagne d'e-mails d'extorsion envoyée à des dirigeants fin septembre. Oracle a publié un correctif d'urgence le 4 octobre."
authors:
    - "gabin"
---

Le 29 septembre, des dirigeants de nombreuses entreprises ont reçu des e-mails affirmant le vol de données de leur Oracle E-Business Suite, au nom du groupe Cl0p. Derrière ces messages : CVE-2025-61882, une faille notée 9,8 sur 10, exploitable sans authentification. Selon Google et Mandiant, ce qui est probablement cette faille était exploité dès le 9 août, huit semaines avant le correctif d'urgence du 4 octobre.

![Chronologie de la campagne contre Oracle E-Business Suite](chronologie.png)

## Une faille exploitée en silence

CVE-2025-61882 touche E-Business Suite 12.2.3 à 12.2.14 (composant BI Publisher Integration) : une requête HTTP suffit à prendre le contrôle du serveur. La chaîne divulguée le 3 octobre sur Telegram combine au moins cinq faiblesses (SSRF, injection CRLF, contournement d'authentification, injection de template XSL) jusqu'à l'exécution de code. En août, les attaquants stockaient un template malveillant dans la base via `SyncServlet`, déclenché par l'aperçu de template ; des payloads Java tournaient en mémoire, des commandes partaient du compte `applmgr`.

## Des e-mails aux dirigeants

Les e-mails partaient de centaines, voire de milliers de comptes tiers compromis, probablement via des logs d'infostealers, avec en preuve des listings de fichiers réels de mi-août. Les adresses de contact figuraient sur le site de fuites de Cl0p depuis au moins mai 2025 ; aucun montant n'était demandé et, au 9 octobre, aucune victime n'y était publiée. Google n'a pas attribué formellement la campagne : l'acteur se réclame de Cl0p, avec des chevauchements avec FIN11.

![Description de l'alerte Oracle CVE-2025-61882](alerte-oracle.png)
*L'[alerte de sécurité d'Oracle](https://www.oracle.com/security-alerts/alert-cve-2025-61882.html), publiée le 4 octobre 2025.*

## Ce qu'il faut faire

- Appliquer le correctif d'urgence du 4 octobre (prérequis : CPU d'octobre 2023) ; la CISA l'a ajouté à son catalogue le 6 octobre.
- Chercher dans `XDO_TEMPLATES_B` et `XDO_LOBS` des templates au code `TMP` ou `DEF`, et surveiller les requêtes vers `/OA_HTML/SyncServlet`, `/OA_HTML/configurator/UiServlet` et l'aperçu de template.
- Bloquer le trafic sortant non essentiel des serveurs EBS, que les payloads utilisent pour joindre leurs serveurs.

Le 11 octobre, Oracle a corrigé une seconde faille, CVE-2025-61884 ; Google reste incertain sur la chaîne qui correspond à CVE-2025-61882. Même mode opératoire que contre MOVEit et Cleo : zero-day, vol de données, extorsion différée — Google anticipe d'autres campagnes du même type.

## Sources

- [Alerte de sécurité Oracle CVE-2025-61882](https://www.oracle.com/security-alerts/alert-cve-2025-61882.html)
- [Google Threat Intelligence / Mandiant : analyse de la campagne](https://cloud.google.com/blog/topics/threat-intelligence/oracle-ebusiness-suite-zero-day-exploitation)
- [Fiche CVE-2025-61882 du NVD, avec l'entrée CISA KEV](https://nvd.nist.gov/vuln/detail/CVE-2025-61882)
- [Bulletin CERT-FR CERTFR-2025-ACT-042](https://www.cert.ssi.gouv.fr/actualite/CERTFR-2025-ACT-042/)
- [watchTowr Labs : analyse de la chaîne d'exploitation](https://labs.watchtowr.com/well-well-well-its-another-day-oracle-e-business-suite-pre-auth-rce-chain-cve-2025-61882well-well-well-its-another-day-oracle-e-business-suite-pre-auth-rce-chain-cve-2025-61882/)
