---
title: "eMudhra : des certificats compromis signalés à Mozilla"
coverTitle: "Clés eMudhra faibles"
coverKicker: "Bug Mozilla 2083449"
date: 2026-10-20
showHero: false
tags: ["eMudhra", "TLS", "Certificats", "Mozilla", "PKI"]
summary: "Le 17 octobre, Mozilla a reçu le signalement que les clés privées de huit certificats intermédiaires de l'autorité eMudhra étaient récupérables par n'importe qui. Bloqués en quelques heures et révoqués le lendemain, ils ont poussé Mozilla à retirer le 20 octobre sa confiance dans la racine ECC d'eMudhra — un retrait qu'eMudhra présente comme volontaire et sans lien avec l'incident."
authors:
  - "gabin"
---

Le 17 octobre à 20:06 UTC, Mozilla a été alertée : les clés privées de huit certificats intermédiaires de l'autorité de certification indienne eMudhra sont compromises. Six émettent des certificats TLS reconnus par Chrome, Mozilla, Microsoft et Apple ; deux signent du code (Microsoft). Récupérables par n'importe qui à partir des certificats publics, ces clés permettent d'émettre des certificats HTTPS frauduleux pour n'importe quel domaine.

## Des clés récupérables par n'importe qui

Générées le 30 avril 2025 lors d'une cérémonie de génération, les huit clés privées P-384 sont trop faibles : des entiers inférieurs à 256, des valeurs quasi nulles retrouvables instantanément. Mozilla les a recalculées le 17 à 21:48 UTC. eMudhra attribue le défaut à une erreur du script de cérémonie, pendant un test d'export (wrap/unwrap).

![Chronologie de l'incident eMudhra, du 30 avril 2025 au 20 octobre 2026](chronologie.png)

## Une réponse en quelques heures

Chrome a bloqué les six intermédiaires TLS par CRLSet dès 19:45 UTC le 17 octobre. Mozilla a déployé OneCRL à 22:59 UTC pour tous les utilisateurs en configuration standard, sans mise à jour. eMudhra a révoqué les huit certificats le 18 au matin (motif caCompromise) et Mozilla a rendu l'incident public sur Bugzilla. Sectigo, qui avait contre-signé certains certificats, a achevé sa révocation le 19.

![Début de la description du bug 2083449 : signalement reçu le 17 octobre à 20:06 UTC, OneCRL déployé à 22:59 UTC](bugzilla.png)
*Le récit de la réponse de Mozilla dans le [bug 2083449](https://bugzilla.mozilla.org/show_bug.cgi?id=2083449), ouvert le 18 octobre 2026.*

## Ce que ça change pour la confiance TLS

Le 20 octobre, Mozilla a sorti Firefox 158.0.1, mis à jour NSS (3.131.1) et retiré d'urgence sa confiance dans la racine ECC d'eMudhra, emSign ECC Root CA - G3. Chrome retirera cette racine de son magasin. eMudhra a cessé d'émettre depuis cette chaîne et estime à 30 000 les certificats à migrer vers sa chaîne RSA, dont 97 % via ACME.

Mozilla préfère retirer la racine plutôt que se fier à la révocation : beaucoup de terminaisons n'obtiennent pas efficacement cette information. Chrome indique qu'aucun certificat TLS de ces intermédiaires n'apparaissait dans les logs CT avant le 17 : aucun certificat frauduleux n'a pu être accepté par un navigateur imposant CT. eMudhra affirme qu'aucun certificat final n'a été émis.

Reste la confiance dans les autres autorités d'eMudhra, évaluée par Mozilla et Chrome. Les serveurs concernés devront migrer vers de nouvelles chaînes.

## Sources

- [Bug 2083449 — eMudhra: Private key compromise of Intermediate Certificates (Bugzilla Mozilla)](https://bugzilla.mozilla.org/show_bug.cgi?id=2083449)
- [Mozilla Security Blog, 20 octobre 2026 : Protecting Firefox users following the compromise of eMudhra intermediate certificates](https://blog.mozilla.org/security/2026/10/20/protecting-firefox-users-following-the-compromise-of-emudhra-intermediate-certificates/)
- [Fil dev-security-policy : messages de Mozilla et du Chrome Root Program, 20 octobre 2026](https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/0R3XLJL6FuE)
- [Communiqué eMudhra du 20 octobre 2026 (archive Wayback du 20 octobre 2026)](https://web.archive.org/web/20261020194816/https://emudhra.com/en/post/certificate-security-incident)
