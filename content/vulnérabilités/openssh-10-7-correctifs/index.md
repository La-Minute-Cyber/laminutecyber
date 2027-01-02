---
title: "OpenSSH 10.7 : près de 300 changements, en partie trouvés par l'IA, et les clés P-384 par défaut"
coverTitle: "OpenSSH 10.7"
coverKicker: "Mise à jour · 28 décembre 2026"
date: 2026-12-28
format: "article"
showHero: False
tags: ["OpenSSH", "SSH", "Linux", "Cryptographie post-quantique", "IA", "Mise à jour"]
summary: "OpenSSH 10.7 corrige un nombre de bogues sans précédent, dont 53 points de sécurité, après un afflux de signalements venus d'outils d'IA. Les développeurs publieront plus souvent et commencent à retirer les échanges de clés classiques."
authors:
  - "gabin"
---

OpenSSH 10.7, publié le 28 décembre, est la plus grosse mise à jour récente du logiciel qui sert à administrer la plupart des serveurs Linux et BSD. Selon les [notes de version](https://www.openssh.com/releasenotes.html), les développeurs ont intégré en deux mois et demi plus de changements que pendant toute l'année 2025. Ils l'attribuent aux signalements de la communauté et à l'outil d'Anthropic qui analyse les logiciels libres : beaucoup de rapports récents viennent d'outils d'IA.

![Nombre de changements listés dans les notes de version, de 49 pour 10.0 à 293 pour 10.7](entrees.png)

## Des mises à jour plus fréquentes

L'équipe a remarqué que des failles trouvées par l'IA étaient ensuite redécouvertes par d'autres chercheurs. Elle en conclut que des attaquants qui ne signalent rien peuvent les trouver aussi, et publiera donc plus souvent, sans attendre la version prévue. Sur les 53 points de sécurité, tous sauf trois ont selon elle un impact limité ou sont difficiles à atteindre en pratique. Les trois autres : une corruption mémoire du client dans le mode de multiplexage « -O proxy », qui n'est pas activé par défaut, face à un serveur malveillant ; une substitution de ticket Kerberos, possible seulement pour un attaquant placé entre le serveur et son KDC ; une usurpation de serveur quand la bibliothèque LDNS est mal configurée. Les notes ne signalent aucune exploitation.

![Début des notes de version d'OpenSSH 10.7](notes-openssh.png)
*Les [notes de version d'OpenSSH 10.7](https://www.openssh.com/txt/release-10.7), 28 décembre 2026.*

## Moins de cryptographie classique

La version fait aussi un premier pas vers la cryptographie post-quantique. `ssh-keygen` crée désormais par défaut des clés ECDSA sur P-384 au lieu d'Ed25519, et les signatures hybrides post-quantiques passent en tête des préférences. La prochaine version désactivera par défaut le Diffie-Hellman à corps fini côté client, et côté serveur l'ECDH sur des corps premiers de moins de 384 bits. Cela rejoint [la liste publiée le 30 décembre](/news/post-quantique-quatre-familles/) par cinq agences américaines, qui visait Ed25519 et P-256.

## Ce qu'il faut faire

Installer 10.7 dès que la distribution la propose, et lire les 36 changements « potentiellement incompatibles » : par exemple, un nom d'hôte contenant `*` ou `?` est refusé en ligne de commande. Avant la prochaine version, repérer les équipements anciens qui ne parlent que les échanges de clés visés. La nouvelle option `ssh-keyscan -O json` liste les algorithmes proposés par chaque serveur, pour en faire l'inventaire.

## Sources

- [Notes de version d'OpenSSH 10.7, 28 décembre 2026](https://www.openssh.com/txt/release-10.7) et [historique des notes de version](https://www.openssh.com/releasenotes.html)
- [Annonce de la version sur la liste oss-security](https://www.openwall.com/lists/oss-security/2026/12/28/5)
