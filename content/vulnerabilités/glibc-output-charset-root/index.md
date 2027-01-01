---
title: "glibc : une faille vieille de 26 ans donne les droits root à un utilisateur local sur la plupart des distributions Linux"
coverTitle: "glibc : root en local"
coverKicker: "CVE-2026-136270"
date: 2026-12-29
format: "article"
showHero: False
tags: ["glibc", "Linux", "Élévation de privilèges", "setuid", "CVE"]
summary: "La faille CVE-2026-136270 de la glibc permet à un utilisateur sans privilège de devenir root via la variable OUTPUT_CHARSET et un programme comme su. Le correctif est sorti le 8 décembre ; les chercheurs ont publié leurs détails le 29."
authors:
  - "gabin"
---

Un utilisateur sans privilège peut obtenir les droits root sur la plupart des distributions Linux grâce à une faille de la glibc, la bibliothèque C présente sur la quasi-totalité d'entre elles. Identifiée CVE-2026-136270 et notée 7,8 sur 10, elle touche les versions 2.2 à 2.44, selon l'[avis de la glibc](https://sourceware.org/git/?p=glibc.git;a=blob_plain;f=advisories/GLIBC-SA-2026-0033). Le correctif a été publié le 8 décembre ; les chercheurs de Wakefield, qui l'ont trouvée, ont détaillé la méthode le 29.

## Une variable oubliée depuis 1999

La variable OUTPUT_CHARSET choisit l'encodage des messages traduits. Depuis son ajout en 1999, la glibc ne la retire pas avant de lancer un programme setuid, qui s'exécute en root quel que soit l'utilisateur. En la réglant sur UTF-7, un attaquant fait perdre au message d'erreur de su l'octet qui marque sa fin. Ce texte, qui déborde sur des octets qu'il contrôle, sert ensuite de format à la fonction fprintf, ce qui lui permet d'écrire en mémoire.

![Les quatre étapes de l'attaque, du réglage de la variable au shell root](mecanisme.png)

Wakefield dit avoir obtenu un shell root sur Debian, Ubuntu en version bureau, RHEL, Fedora, Amazon Linux, Arch et openSUSE, en quelques secondes à une demi-heure selon le système. La technique suppose une glibc 2.33 ou plus récente, ou les changements de 2.32 et 2.33 rétroportés, et des traductions installées. Les images serveur et cloud d'Ubuntu sans pack de langue, Alpine et la plupart des images de conteneurs y échappent, selon les chercheurs. Aucune exploitation dans la nature n'est signalée.

## Ce qu'il faut faire

- **Mettre à jour la glibc** avec le gestionnaire de paquets, en priorité sur les serveurs partagés, les machines qui hébergent des comptes non fiables et les conteneurs qui embarquent des traductions (Wakefield cite les images Docker officielles de PostgreSQL).
- Vérifier la version corrigée de sa distribution : par exemple 2.36-9+deb12u15 pour Debian 12 et 2.39-0ubuntu8.13 pour Ubuntu 24.04. Ubuntu 20.04 est encore marquée vulnérable.
- Redémarrer les services, ou la machine, pour que la nouvelle bibliothèque soit chargée.

![Extrait du suivi de sécurité de Debian pour CVE-2026-136270](tracker-debian.png)
*Le [suivi de sécurité de Debian](https://security-tracker.debian.org/tracker/CVE-2026-136270) pour CVE-2026-136270, avec les versions corrigées.*

Comme Looney Tunables en 2023, la faille passe par une variable d'environnement transmise aux programmes setuid. Elle ne donne pas d'accès à distance, mais sur une machine non corrigée, elle transforme un simple compte volé en accès administrateur.

## Sources

- [Avis de la glibc GLIBC-SA-2026-0033](https://sourceware.org/git/?p=glibc.git;a=blob_plain;f=advisories/GLIBC-SA-2026-0033)
- [Annonce sur la liste oss-security, 29 décembre 2026](https://www.openwall.com/lists/oss-security/2026/12/29/12)
- [Wakefield : analyse technique et distributions testées](https://wakefield.co/research/glibc-local-privilege-escalation)
- [Suivi de sécurité Debian](https://security-tracker.debian.org/tracker/CVE-2026-136270)
- [Ubuntu : CVE-2026-136270](https://ubuntu.com/security/CVE-2026-136270)
- [Red Hat : CVE-2026-136270](https://access.redhat.com/security/cve/cve-2026-136270)
