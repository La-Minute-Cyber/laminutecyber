---
title: "Erlang/OTP : la faille SSH notée 10/10 est désormais exploitée"
coverTitle: "Erlang/OTP SSH"
coverKicker: "CVE-2025-32433"
date: 2025-06-10
showHero: false
tags: ["CVE", "Erlang", "SSH", "KEV"]
summary: "CVE-2025-32433 permet d'exécuter du code sur un serveur SSH Erlang/OTP sans s'authentifier. Corrigée en avril, elle vient d'entrer dans le catalogue des failles exploitées de la CISA."
authors:
  - "lucas"
---

L'agence américaine CISA a ajouté le 9 juin [CVE-2025-32433](https://nvd.nist.gov/vuln/detail/CVE-2025-32433) à son catalogue des vulnérabilités activement exploitées (KEV). La faille touche le serveur SSH fourni avec Erlang/OTP, une plateforme très présente dans les télécoms et les équipements réseau.

## Ce qui ne va pas

Des chercheurs de l'université de la Ruhr à Bochum ont découvert en avril que le serveur SSH d'Erlang/OTP accepte des messages du protocole de connexion avant que le client se soit authentifié. Un attaquant qui peut joindre le port SSH peut donc lancer des commandes, avec les droits du démon SSH, sans identifiant.

Plusieurs preuves de concept sont publiques depuis la fin avril, et l'exploitation est simple. Les chercheurs conseillent de considérer comme vulnérable toute application qui utilise la bibliothèque SSH d'Erlang/OTP pour offrir un accès à distance.

## Versions corrigées

- OTP-27.3.3
- OTP-26.2.5.11
- OTP-25.3.2.20

Toutes les versions antérieures de ces branches sont touchées.

## Ce qu'il faut faire

Mettre à jour Erlang/OTP, ou le produit qui l'embarque dès que son éditeur publie un correctif (plusieurs équipementiers ont publié leurs propres avis). En attendant, désactiver le serveur SSH intégré s'il n'est pas utilisé, ou le rendre inaccessible depuis Internet par filtrage réseau. La bannière SSH d'un serveur Erlang commence par `SSH-2.0-Erlang/`, ce qui permet de repérer les instances exposées dans un inventaire.

## Sources

- [CVE-2025-32433 sur le NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-32433)
- [Avis de sécurité Erlang/OTP sur GitHub](https://github.com/erlang/otp/security/advisories/GHSA-37cp-fgq5-7wc2)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
