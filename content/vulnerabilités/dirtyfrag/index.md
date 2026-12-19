---
title: "Linux : « Dirty Frag », un exploit public avant les correctifs pour deux failles du noyau"
coverTitle: "Dirty Frag"
coverKicker: "CVE-2026-43500"
date: 2026-05-11
showHero: false
tags: ["Linux", "Noyau", "CVE", "Élévation de privilèges", "RxRPC"]
summary: "Le 7 mai 2026, le chercheur Hyunwoo Kim publie « Dirty Frag » : l'enchaînement de deux failles du noyau Linux, CVE-2026-43284 et CVE-2026-43500, qui donne les droits root à un utilisateur local. Un exploit fonctionnel était déjà public, l'embargo ayant été rompu avant la sortie des correctifs."
authors:
  - "gabin"
---

Le 7 mai 2026, le chercheur indépendant Hyunwoo Kim publie « Dirty Frag », l'enchaînement de deux failles du noyau Linux — CVE-2026-43284 dans le sous-système ESP/IPsec et CVE-2026-43500 dans RxRPC — qui permet à un utilisateur local non privilégié d'obtenir les droits root sur la plupart des distributions. Un exploit fonctionnel est publié le jour même, avant tout correctif : l'embargo, prévu jusqu'au 12 mai, a été rompu par un tiers.

![Chronologie de la divulgation de Dirty Frag](chronologie.png)

## Un exploit reconstruit à partir du correctif public

Fin avril, Kim avait soumis ses correctifs sur netdev, une liste publique. Le 7 mai, un autre chercheur, SiCk, publie son propre exploit en expliquant l'avoir construit à partir du commit public, sans accès à l'embargo (c'est son compte, sur oss-security). À la demande des mainteneurs de linux-distros, Kim publie alors son analyse, son exploit et un contournement temporaire : aucun correctif ni CVE n'existe encore.

![Le message de Hyunwoo Kim sur oss-security](capture-oss.png)
*Le [message de Hyunwoo Kim](https://www.openwall.com/lists/oss-security/2026/05/07/8) sur la liste oss-security, dans la nuit du 7 au 8 mai 2026.*

## Ce que fait la faille RxRPC

Le mécanisme appartient à la famille de Dirty Pipe et Copy Fail : `splice()` plante dans un paquet réseau une page du cache de fichiers que l'attaquant ne peut que lire, et le déchiffrement « en place » du noyau écrit dans cette page. Pour CVE-2026-43500, l'exploit modifie la première ligne de `/etc/passwd` : le mot de passe de root devient vide, `pam_unix` l'accepte sans invite (`nullok`) et `su` ouvre une session root. Notée 7,8/10 par le NVD, la faille existe depuis juin 2023 et ne demande aucun privilège ; le module `rxrpc` est chargé par défaut sur Ubuntu.

## Ce qu'il faut faire

Au 8 mai, aucun correctif universel n'existait sur les noyaux stables, selon le Centre canadien pour la cybersécurité. En attendant le noyau corrigé de sa distribution, le chercheur recommande de bloquer les modules `esp4`, `esp6` et `rxrpc`, puis de mettre à jour. Les correctifs sont entrés dans le noyau mainline les 8 mai (CVE-2026-43284) et 10 mai (CVE-2026-43500).

L'épisode montre que la divulgation coordonnée ne protège que si le correctif reste confidentiel : publié sur une liste publique, il suffit à reconstruire la faille. Reste à savoir quand les distributions livreront les noyaux corrigés.

## Sources

- [Analyse technique et exploit de Hyunwoo Kim (V4bel/dirtyfrag)](https://github.com/V4bel/dirtyfrag)
- [Message de Hyunwoo Kim sur oss-security, 7 mai 2026](https://www.openwall.com/lists/oss-security/2026/05/07/8)
- [Message de SiCk sur oss-security, 7 mai 2026](https://www.openwall.com/lists/oss-security/2026/05/07/12)
- [Fiche CVE-2026-43500 (NVD)](https://nvd.nist.gov/vuln/detail/CVE-2026-43500)
- [Fiche CVE-2026-43284 (NVD)](https://nvd.nist.gov/vuln/detail/CVE-2026-43284)
- [Bulletin CERT-FR CERTFR-2026-ACT-021, 11 mai 2026](https://www.cert.ssi.gouv.fr/actualite/CERTFR-2026-ACT-021/)
- [Alerte AL26-011 du Centre canadien pour la cybersécurité, 8 mai 2026](https://www.cyber.gc.ca/en/alerts-advisories/al26-011-vulnerabilities-affecting-linux-cve-2026-43284-cve-2026-43500)
