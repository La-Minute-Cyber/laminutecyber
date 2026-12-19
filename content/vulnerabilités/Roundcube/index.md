---
title: "Roundcube : une RCE post-authentification corrigée après dix ans"
coverTitle: "Roundcube"
coverKicker: "CVE-2025-49113"
date: 2025-06-05
showHero: false
tags: ["CERT-FR", "Roundcube", "CVE", "Webmail"]
summary: "CVE-2025-49113 permet à n'importe quel utilisateur connecté d'exécuter du code sur le serveur Roundcube. Le correctif est sorti le 1er juin, l'exploit a suivi quelques jours plus tard."
authors:
  - "lucas"
---

Le CERT-FR a publié une alerte ([CERTFR-2025-ALE-008](https://cert.ssi.gouv.fr/alerte/CERTFR-2025-ALE-008/)) sur Roundcube, le webmail open source que l'on retrouve préinstallé chez beaucoup d'hébergeurs via cPanel ou Plesk. La faille, [CVE-2025-49113](https://nvd.nist.gov/vuln/detail/CVE-2025-49113), est notée 9,9 sur 10.

## Ce qui ne va pas

Le script `program/actions/settings/upload.php` récupère un paramètre `_from` dans l'URL sans le valider. Ce paramètre finit par être désérialisé par PHP, ce qui permet d'injecter un objet construit par l'attaquant et, au bout de la chaîne, d'exécuter des commandes avec les droits du serveur web.

La seule condition est d'avoir un compte. N'importe quel utilisateur de la messagerie, ou n'importe qui ayant volé ses identifiants, peut donc prendre la main sur le serveur, et sur toutes les boîtes qu'il héberge. Le code fautif était présent depuis une dizaine d'années.

La faille a été trouvée par Kirill Firsov (FearsOff). Le correctif est sorti le 1er juin, les détails techniques et une preuve de concept ont été publiés peu après, et un exploit était déjà proposé à la vente sur des forums.

## Qui est concerné

- Roundcube 1.6.x jusqu'à 1.6.10 inclus
- Roundcube 1.5.x avant 1.5.10

## Ce qu'il faut faire

Passer en [1.6.11 ou 1.5.10](https://roundcube.net/news/2025/06/01/security-updates-1.6.11-and-1.5.10). Si votre webmail est fourni par un hébergeur, vérifiez la version affichée dans « À propos ». Pour savoir si vous avez été visé, cherchez dans les logs web des requêtes vers `settings/upload` contenant un paramètre `_from` inhabituel.

## Sources

- [Alerte CERTFR-2025-ALE-008](https://cert.ssi.gouv.fr/alerte/CERTFR-2025-ALE-008/)
- [Annonce Roundcube 1.6.11 / 1.5.10](https://roundcube.net/news/2025/06/01/security-updates-1.6.11-and-1.5.10)
- [CVE-2025-49113 sur le NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-49113)
