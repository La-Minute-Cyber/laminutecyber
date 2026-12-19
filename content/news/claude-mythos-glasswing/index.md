---
title: "Claude Mythos Preview : un modèle de recherche de failles gardé en accès restreint"
coverTitle: "Claude Mythos Preview"
coverKicker: "Anthropic · 7 avril 2026"
date: 2026-04-07
showHero: False
tags: ["Anthropic", "Intelligence artificielle", "Zero-day", "FreeBSD", "OpenBSD"]
summary: "Le 7 avril 2026, Anthropic annonce Project Glasswing : douze partenaires ont accès à Claude Mythos Preview, un modèle non publié qui trouve des failles anciennes dans les logiciels critiques. L'accès reste restreint le temps de corriger."
authors:
    - "gabin"
---

Le 7 avril 2026, Anthropic a annoncé Project Glasswing, qui réunit douze partenaires — dont AWS, Apple, Google, Microsoft, NVIDIA et la Linux Foundation — autour de Claude Mythos Preview, un modèle frontier non publié. Selon Anthropic, il trouve et exploite des failles logicielles mieux que tous les humains sauf les plus qualifiés. Plutôt que de le vendre, l'entreprise le prête à des défenseurs.

## Des failles vieux de 16 à 27 ans

En quelques semaines, il a trouvé des milliers de zero-days, dont beaucoup critiques, dans tous les grands systèmes d'exploitation et navigateurs. Anthropic n'en détaille qu'une partie, déjà corrigée :

- OpenBSD : un bug vieux de 27 ans dans les accusés de réception TCP (SACK) permettait de planter une machine à distance. Corrigé le 25 mars (errata 025), classé par OpenBSD en correctif de fiabilité, pas de sécurité.
- FreeBSD : un débordement de pile vieux de 17 ans dans la validation RPCSEC_GSS du serveur NFS (CVE-2026-4747) permettait une exécution de code dans le noyau. Corrigé le 26 mars.
- FFmpeg : un bug vieux de 16 ans dans le décodage H.264, sur une ligne parcourue cinq millions de fois par les tests automatisés sans être vue. Anthropic le juge peu critique.

Sur le noyau Linux, le modèle a enchaîné plusieurs failles pour passer d'un simple compte utilisateur au contrôle total de la machine.

![Scores de Mythos Preview et d'Opus 4.6 sur trois benchmarks](benchmarks.png)

Plus de 99 % des failles trouvées ne sont pas encore corrigées : en attendant les correctifs, Anthropic n'en publie qu'une empreinte cryptographique.

![En-tête de l'avis de sécurité FreeBSD-SA-26:08](avis-freebsd.png)
*L'[avis FreeBSD-SA-26:08](https://www.freebsd.org/security/advisories/FreeBSD-SA-26:08.rpcsec_gss.asc) du 26 mars 2026 crédite la découverte à « Nicholas Carlini using Claude, Anthropic ».*

## Un accès contrôlé, pas une publication

Plus de 40 autres organisations qui maintiennent des logiciels critiques ont aussi reçu un accès. Anthropic y consacre 100 M$ de crédits d'usage et 4 M$ de dons à la sécurité open source. Après cette phase, le modèle sera facturé 25 $ par million de tokens en entrée et 125 $ en sortie, sans publication grand public. Anthropic publiera un bilan sous 90 jours et dit discuter avec les autorités américaines.

Selon Anthropic, ces capacités finiront par se répandre, y compris chez des attaquants. La question ouverte : combien de temps les défenseurs garderont-ils une longueur d'avance ?

## Sources

- [Project Glasswing, Anthropic, 7 avril 2026](https://www.anthropic.com/glasswing)
- [Claude Mythos Preview's cybersecurity capabilities, Frontier Red Team, 7 avril 2026](https://red.anthropic.com/2026/mythos-preview/)
- [Avis FreeBSD-SA-26:08 (CVE-2026-4747), 26 mars 2026](https://www.freebsd.org/security/advisories/FreeBSD-SA-26:08.rpcsec_gss.asc)
- [Errata OpenBSD 7.8, correctif 025 du 25 mars 2026](https://www.openbsd.org/errata78.html)
