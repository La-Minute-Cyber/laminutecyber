---
title: "Bug de l'an 2038 : le 19 janvier, les horloges 32 bits reviennent en 1901"
coverTitle: "Bug de l'an 2038"
coverKicker: "19 janvier 2038 · 03:14:07 UTC"
date: 2026-01-05
showHero: False
tags: ["Bug de l'an 2038", "Unix", "Systèmes embarqués", "time_t"]
summary: "Le 19 janvier 2038 à 03:14:07 UTC, les systèmes qui comptent le temps en secondes sur un entier signé de 32 bits atteignent leur maximum et débordent : leur horloge revient en décembre 1901. Le correctif existe (time_t 64 bits), mais encore faut-il que chaque appareil soit mis à jour."
authors:
  - "gabin"
---

Le 19 janvier 2038 à 03:14:07 UTC, un compteur atteint sa limite. De nombreux systèmes comptent le temps en secondes depuis le 1er janvier 1970 ; sur les plateformes 32 bits, ce compte tient dans un entier signé de 32 bits, le type `time_t` du C. Or ce compteur plafonne à 2 147 483 647 : une seconde plus tard, il déborde, devient négatif, et l'horloge croit revenir au 13 décembre 1901. La spécification POSIX.1-2024 l'écrit noir sur blanc : un entier signé de 32 bits échoue en 2038.

![Le mécanisme du bug de l'an 2038, en quatre étapes](mecanisme-2038.png)

## Le bug peut frapper avant 2038

Pas besoin d'attendre 2038 : le débordement se produit dès qu'un programme calcule une date future trop lointaine. En mai 2006, des opérateurs du serveur web AOLserver ont signalé sur leur liste de diffusion des plantages causés par un délai d'attente d'un milliard de secondes (près de 32 ans) ajouté à l'heure courante : la somme dépassait le maximum 32 bits. Délais d'attente, sessions, échéances : tout calcul de date lointaine est exposé.

![Extrait de la spécification POSIX.1-2024, page time()](spec-posix-2038.png)
*La [spécification POSIX.1-2024](https://pubs.opengroup.org/onlinepubs/9799919799/functions/time.html), page `time()` : un entier signé 32 bits « fails in the year 2038 », un non signé 32 bits tenant jusqu'en 2106.*

## Qui est concerné

Les architectures 64 bits ne sont pas touchées. Le risque porte sur les systèmes 32 bits encore en service — automobile, objets connectés, routeurs, automates, téléviseurs — que Debian dit encore livrés aujourd'hui, parfois pour durer jusqu'en 2038. Debian a mené en 2024 la transition de ses architectures armel et armhf vers un `time_t` 64 bits — i386 reste en 32 bits pour faire tourner d'anciens binaires — avec `_TIME_BITS=64` activé par défaut dans dpkg-buildflags. Côté stockage, ext4 enregistre déjà des dates jusqu'en mai 2446.

## Ce qu'il faut faire

- Inventorier les appareils et logiciels 32 bits encore en service, surtout ceux qui manipulent des dates.
- Mettre à jour système et bibliothèques vers des versions à `time_t` 64 bits.
- Vérifier les formats de fichiers et bases de données qui stockent des timestamps sur 32 bits.

L'échéance la plus proche de cette famille n'est d'ailleurs pas 2038 : NTP, qui compte les secondes depuis 1900 sur 32 bits non signés, change d'ère en 2036. Reste la question ouverte : combien d'appareils vendus aujourd'hui tourneront encore en janvier 2038 ?

## Sources

- [Spécification POSIX.1-2024, fonction `time()`](https://pubs.opengroup.org/onlinepubs/9799919799/functions/time.html)
- [Wiki glibc : Y2038 Proofness Design](https://sourceware.org/glibc/wiki/Y2038ProofnessDesign)
- [Wiki Debian : ReleaseGoals/64bit-time](https://wiki.debian.org/ReleaseGoals/64bit-time)
- [Liste de diffusion AOLserver, mai 2006 (archive)](https://web.archive.org/web/20100104130626/http://www.mail-archive.com/aolserver@listserv.aol.com/msg09844.html)
- [RFC 5905 (NTPv4)](https://www.rfc-editor.org/rfc/rfc5905.txt)
- [Wiki kernel.org : Ext4 Disk Layout](https://ext4.wiki.kernel.org/index.php/Ext4_Disk_Layout)
