---
title: "Cisco ASA : deux zero-days chaînés et une directive d'urgence de la CISA"
coverTitle: "Cisco ASA"
coverKicker: "CVE-2025-20333 · 20362"
date: 2025-09-25
showHero: false
tags: ["Cisco", "Zero-day", "CVE", "CISA", "ArcaneDoor"]
summary: "Deux failles zero-day des pare-feu Cisco ASA et FTD, qui une fois chaînées peuvent donner le contrôle total d'un appareil sans authentification, sont exploitées dans une campagne liée à ArcaneDoor. La CISA a ordonné aux agences fédérales américaines de corriger d'ici au 26 septembre ou de déconnecter leurs équipements en fin de support."
authors:
  - "gabin"
---

Le 25 septembre 2025, Cisco a corrigé deux failles zero-day de ses pare-feu ASA et FTD, exploitées sur des appareils exposés. Le même jour, la CISA émettait une directive d'urgence (ED 25-03) imposant aux agences fédérales des correctifs avant la fin du 26 septembre et la déconnexion des modèles en fin de support au 30 septembre. Cisco évalue avec une « confiance élevée » que l'attaquant est celui d'ArcaneDoor.

## Deux failles qui se chaînent

CVE-2025-20362 (6,5/10) donne accès sans authentification à des pages réservées du VPN d'accès distant. CVE-2025-20333 (9,9/10) permet d'exécuter du code en root avec des identifiants VPN valides. Chaînées, elles peuvent donner le contrôle total de l'appareil à un attaquant non authentifié, écrit Cisco. Un troisième avis (CVE-2025-20363) est paru le même jour.

![La chaîne d'attaque décrite par Cisco et la CISA](chaine-attaque.png)

## Une persistance qui survit aux mises à jour

Sur six modèles d'ASA 5500-X sans Secure Boot (5512-X, 5515-X, 5525-X, 5545-X, 5555-X, 5585-X), l'attaquant a modifié le ROMMON, le micrologiciel de démarrage : le code malveillant survit aux redémarrages et aux mises à jour. Cisco n'a observé aucune compromission sur les plateformes avec Secure Boot. Les attaquants désactivaient les logs pour échapper à l'analyse. Sollicité en mai 2025 par des agences gouvernementales, Cisco a identifié la faille.

![Bandeau de mise à jour du blog Cisco Talos](talos-arcanedoor.png)
*La [mise à jour du 25 septembre 2025](https://blog.talosintelligence.com/arcanedoor-new-espionage-focused-campaign-found-targeting-perimeter-network-devices/) du blog de Cisco Talos, qui documentait ArcaneDoor en avril 2024.*

## Ce qu'il faut faire

- Installer une version corrigée si les services VPN web sont activés : **9.12.4.72** ou **9.14.4.28** pour les trains 9.12 et 9.14. En attendant, désactiver ces services réduit le risque.
- Réinitialiser l'appareil et remplacer mots de passe, certificats et clés, toute la configuration étant non fiable en cas de compromission suspectée.
- Chercher `firmware_update.log` sur `disk0:` après la mise à jour : sur ces modèles, sa présence signale qu'un ROMMON modifié a été détecté et nettoyé.

En avril 2024, ArcaneDoor utilisait deux autres zero-days et les portes dérobées Line Dancer et Line Runner. Dix-sept mois plus tard, le même acteur vise les mêmes équipements, sans attribution officielle à un État.

## Sources

- [Avis Cisco CVE-2025-20333](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-webvpn-z5xP8EUB)
- [Avis Cisco CVE-2025-20362](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-webvpn-YROOTUW)
- [Cisco Event Response : Continued Attacks Against Cisco Firewalls](https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks)
- [Directive d'urgence ED 25-03 de la CISA](https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices)
- [Blog Cisco Talos : ArcaneDoor](https://blog.talosintelligence.com/arcanedoor-new-espionage-focused-campaign-found-targeting-perimeter-network-devices/)
- Fiches NVD : [CVE-2025-20333](https://nvd.nist.gov/vuln/detail/CVE-2025-20333), [CVE-2025-20362](https://nvd.nist.gov/vuln/detail/CVE-2025-20362), [CVE-2025-20363](https://nvd.nist.gov/vuln/detail/CVE-2025-20363)
