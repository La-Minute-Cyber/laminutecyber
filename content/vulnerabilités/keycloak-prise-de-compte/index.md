---
title: "Keycloak : une faille critique permet de se connecter comme n'importe quel utilisateur, son exploitation est soupçonnée"
coverTitle: "Prise de compte Keycloak"
coverKicker: "CVE-2026-127227"
date: 2026-12-20
showHero: False
tags: ["Keycloak", "Red Hat", "CVE", "CERT-FR", "Authentification"]
summary: "Corrigée le 15 décembre dans Keycloak 26.8.3, la faille CVE-2026-127227 permet, avec un simple compte chez un fournisseur d'identité externe, de se connecter comme n'importe quel utilisateur, administrateurs compris. Une preuve de concept est publique et des intrusions où elle aurait servi font l'objet d'enquêtes."
authors:
    - "gabin"
---

Le 15 décembre, le projet Keycloak a publié la version 26.8.3, qui corrige notamment CVE-2026-127227. Selon Red Hat, cette faille permet à un attaquant disposant d'un compte valide chez un fournisseur d'identité externe de se connecter comme n'importe quel utilisateur local, administrateurs du royaume compris, sans mot de passe ni double authentification. Red Hat la note 9,6 sur 10, le CERT-FR 9,8. Une preuve de concept est publique depuis le 16 décembre, selon le CERT-FR. Le 20 décembre, BleepingComputer a rapporté que des intervenants enquêtaient sur des intrusions où la faille est soupçonnée d'avoir servi de porte d'entrée.

![Schéma en quatre étapes : un compte externe valide, une connexion déléguée, un changement d'utilisateur dans la session, la prise du compte de la cible](mecanisme.png)

## Ce qui ne va pas

Keycloak, logiciel libre de gestion des identités, assure la connexion unique de nombreuses applications. Il peut déléguer l'authentification à un fournisseur d'identité externe. À la fin de ce parcours, il note dans la session que l'étape est terminée, mais pas quel utilisateur l'a terminée. Un attaquant qui connaît le nom d'utilisateur de sa cible peut alors changer l'utilisateur actif de la session et hériter de ses droits.

## Une exploitation non confirmée

Selon BleepingComputer, les limites des journaux de Keycloak empêchent les enquêteurs d'établir avec certitude que la faille a servi. Au 23 décembre, ni Red Hat ni le CERT-FR ne font état d'exploitation, et la faille ne figure pas au catalogue des failles exploitées de la CISA.

![Extrait de l'avis CERTFR-2026-AVI-1744 du CERT-FR : CVE-2026-127227 notée 9.8, publication d'une preuve de concept le 16 décembre 2026](avis-certfr.png)
*Extrait de l'[avis CERTFR-2026-AVI-1744](https://cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1744/) du CERT-FR, mis à jour le 18 décembre 2026.*

## Ce qu'il faut faire

Seules les installations où la fédération d'identité externe est configurée sont exposées, mais Red Hat ne propose aucun contournement : **il faut mettre à jour**.

- Keycloak : 26.8.3 ;
- Red Hat build of Keycloak : 26.4.19 ou 26.6.10 ;
- Red Hat Single Sign-On : 7.6.15.

La même version corrige 36 autres problèmes de sécurité, dont une prise de compte sans clic via l'authentification WebAuthn sans mot de passe (CVE-2026-114461). Après la mise à jour, il reste à vérifier les comptes administrateurs et les connexions passées par un fournisseur externe : le correctif ferme la porte, il ne fait pas partir un intrus déjà entré.

## Sources

- [Red Hat : fiche CVE-2026-127227](https://access.redhat.com/security/cve/CVE-2026-127227)
- [Keycloak : notes de version 26.8.3](https://www.keycloak.org/2026/12/keycloak-2683-released)
- [Avis du CERT-FR CERTFR-2026-AVI-1744](https://cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1744/)
- [CISA : catalogue des failles exploitées (KEV)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [BleepingComputer : faille Keycloak exploitée selon des intervenants](https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/)
- [IT-Connect : CVE-2026-127227, une exploitation soupçonnée](https://www.it-connect.tech/keycloak-critical-cve-2026-127227-may-be-used-to-hijack-accounts/)
