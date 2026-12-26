---
title: "Anacron : une porte dérobée est restée un an dans Debian testing et a atteint Ubuntu 26.10 avant d'être découverte par Google"
coverTitle: "Porte dérobée dans anacron"
coverKicker: "CVE-2026-159651"
date: 2026-12-24
format: "dossier"
une: 2026-12-26
showHero: False
tags: ["anacron", "Debian", "Ubuntu", "Kali Linux", "Porte dérobée", "Supply chain", "CVE"]
summary: "Une modification acceptée dans anacron en décembre 2025 cachait une porte dérobée capable d'exécuter un fichier précis en root. Debian testing, Kali et Ubuntu 26.10 sont touchés, pas les versions stables ni LTS. Il faut passer à 2.3-53.1 ou 2.3-50ubuntu1.1."
authors:
    - "gabin"
---

Le 24 décembre, l'équipe de sécurité de Google a révélé qu'anacron, le petit programme qui lance les tâches planifiées quotidiennes et hebdomadaires sur de nombreux Linux, contenait depuis un an une porte dérobée. Introduite en décembre 2025 dans le paquet Debian sous couvert d'une nouvelle fonction de vérification, elle permet d'exécuter en root un fichier bien précis déposé dans `/tmp`. Les versions 2.3-46 à 2.3-53 sont touchées : elles sont arrivées dans Debian testing, dans Kali Linux et dans Ubuntu 26.10. Debian a retiré le code le jour même. Ce dossier détaille comment la porte dérobée est entrée, comment elle fonctionne, et ce qu'on ignore encore.

## Qui est concerné

La faille porte l'identifiant CVE-2026-159651. Sa description, reprise par Debian et Ubuntu, insiste sur un point : ce code s'exécute par défaut, en root, dans une distribution Linux de bureau actuellement en production (hors LTS). Ubuntu lui donne la priorité « haute ».

- **Debian** : seules les branches en développement (testing « forky » et unstable « sid ») ont reçu les versions piégées. Debian 12 (2.3-36) et Debian 13 (2.3-43) ne sont pas concernées, le code ayant été ajouté après leur sortie.
- **Ubuntu** : la version 26.10, sortie le 15 octobre 2026, embarque anacron 2.3-50ubuntu1. Les versions LTS 24.04 et 26.04 ne sont pas touchées.
- **Kali Linux** (version continue) et Devuan testing ont aussi reçu une version touchée, selon le recensement de Tenable. Celui-ci signale aussi Raspbian testing, dont l'index ne proposait pas encore la version corrigée le 25 décembre, et des images de SparkyLinux Rolling.

Les correctifs sont publiés pour l'essentiel : **2.3-53.1** pour Debian testing et unstable et pour Kali, **2.3-50ubuntu1.1** pour Ubuntu 26.10 (avis USN-9926-1 du 25 décembre).

![Fiche CVE-2026-159651 du suivi de sécurité Debian : description de la porte dérobée et versions par branche](suivi-debian.png)
*La [fiche CVE-2026-159651 du suivi de sécurité Debian](https://security-tracker.debian.org/tracker/CVE-2026-159651).*

## Une demande de fonction qui préparait le terrain

L'histoire commence le 18 novembre 2025 par un rapport de bogue ordinaire, le n° 1120956. Un contributeur s'y plaint que son journal système a été inondé, une semaine durant, d'erreurs horaires d'anacron après la modification d'un script, et propose qu'anacron vérifie ses scripts avant de les lancer. Le 15 décembre, le même contributeur rédige la modification « add support for checking scripts » : 1 680 lignes ajoutées et 195 supprimées. Le responsable du paquet l'intègre le 16 décembre, la publie dans la version 2.3-46 le 18 décembre, et elle rejoint Debian testing le 22 décembre 2025.

Selon Google, la fonction annoncée existe bel et bien : anacron sait désormais calculer et contrôler l'empreinte de ses fichiers. Mais la porte dérobée se cache dans ce nouveau code. Le rapport de bogue, rédigé par l'auteur même de la modification, lui a servi de justification.

## Comment la porte s'ouvre

Google décrit le mécanisme dans son message à la liste oss-security. Dans `readtab.c`, une liste de messages d'erreur a été ajoutée. L'un d'eux, présenté comme un exemple d'empreinte à copier, contient en réalité une empreinte SHA-256 encodée. Au démarrage, anacron cherche dans `/tmp` un fichier nommé `anacron-` suivi de sept caractères, d'exactement 4 Ko. S'il le trouve, il décode l'empreinte cachée et prépare une tâche supplémentaire, qu'une modification de `main.c` retire des messages du journal.

Au moment de lancer les tâches, une nouvelle fonction censée préparer l'envoi des courriels compare le fichier à l'empreinte. S'ils correspondent, le contenu du fichier devient la « commande d'envoi de courriel », exécutée avec les droits root.

![Schéma en quatre étapes : un fichier de 4 Ko dans /tmp, l'empreinte cachée dans un message d'erreur, une tâche absente du journal, l'exécution en root](mecanisme.png)

Seul un contenu dont l'empreinte vaut `d7f2db3b…64d01d` ouvre la porte. Google n'a pas pu dire ce qu'il contient et suppose un premier étage chargé de lancer d'autre code. Pour prouver que le mécanisme fonctionne, ses chercheurs ont remplacé l'empreinte par la leur dans un binaire vulnérable : leur commande de test s'est exécutée en root.

## Ce que la porte dérobée exige

Son usage suppose de pouvoir écrire un fichier dans `/tmp`, donc un accès local, même sans privilège : un compte utilisateur, un service web compromis, un script malveillant. La description de la CVE note aussi que le contenu attendu n'est sans doute connu que de l'auteur de la porte dérobée. Pour un autre attaquant, elle est inutilisable tant que ce contenu reste secret.

C'est donc moins une faille ouverte à tous qu'une clé privée : elle transforme un accès limité sur une machine en contrôle complet, pour une seule personne ou un seul groupe. Selon Tenable, le message de Google ne fait état d'aucune exploitation, ce qui ne prouve pas qu'elle n'a jamais servi.

## Ce qu'on ignore encore

Trois questions restent sans réponse publique.

- **Qui est l'auteur ?** La modification et le rapport de bogue viennent d'un contributeur extérieur connu seulement par un prénom, une initiale et une adresse Gmail. Rien n'établit son identité.
- **Pourquoi la modification a-t-elle été acceptée ?** Sur oss-security, le chercheur Michal Zalewski juge la fonction « bizarre » et « hors de propos » dans anacron. Il se demande si le responsable du paquet a manqué d'attention ou si son compte a été compromis. Rien ne permet de trancher à ce stade.
- **Quel était le contenu attendu ?** Sans lui, impossible de savoir ce que l'attaquant voulait faire, ni de chercher sa trace sur les machines.

Le parallèle avec xz Utils vient à l'esprit : en 2024, une porte dérobée avait été glissée dans cette bibliothèque de compression (CVE-2024-3094) par un contributeur qui avait gagné la confiance du projet. Ici, il a suffi d'une demande de fonction plausible et d'une modification volumineuse pour qu'un code piégé passe un an dans les dépôts.

## La chronologie

- **18 novembre 2025** : rapport de bogue n° 1120956 demandant la vérification des scripts.
- **16 décembre 2025** : la modification est intégrée au dépôt du paquet ; version 2.3-46 publiée le 18, entrée dans Debian testing le 22.
- **15 octobre 2026** : Ubuntu 26.10 sort avec anacron 2.3-50ubuntu1.
- **23 décembre 2026** : Google prévient l'équipe de sécurité de Debian.
- **24 décembre 2026** : divulgation sur oss-security ; l'équipe de sécurité de Debian annule la modification et publie la version 2.3-53.1.
- **25 décembre 2026** : 2.3-53.1 entre dans Debian testing ; Ubuntu publie 2.3-50ubuntu1.1.

## Ce qu'il faut faire

Sur toute machine sous Debian testing ou unstable, Kali, Raspbian testing ou Ubuntu 26.10, vérifiez la version installée avec `apt policy anacron`, puis mettez à jour. Attention à un piège relevé par Tenable : la version corrigée d'Ubuntu 26.10, 2.3-50ubuntu1.1, tombe numériquement dans la plage « 2.3-46 à 2.3-53 ». Seule 2.3-50ubuntu1 est vulnérable chez Ubuntu.

Si une de ces machines est partagée ou exposée (serveur de test, poste d'un prestataire, conteneur construit sur Debian testing), le correctif ne suffit pas à effacer un usage passé : regardez qui pouvait y écrire dans `/tmp` depuis l'installation. Plus largement, l'affaire rappelle de garder les branches en développement hors de la production, et que la relecture d'une modification de près de 1 700 lignes par un seul responsable reste le maillon faible de nombreux paquets.

## Sources

- [Google Security, message à oss-security : « backdoor in upstream anacron since Dec 2025 », 24 décembre 2026](https://www.openwall.com/lists/oss-security/2026/12/24/12)
- [Suivi de sécurité Debian : CVE-2026-159651](https://security-tracker.debian.org/tracker/CVE-2026-159651)
- [Ubuntu : CVE-2026-159651 et avis USN-9926-1](https://ubuntu.com/security/CVE-2026-159651)
- [Debian, rapport de bogue n° 1120956](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1120956)
- [Dépôt Debian d'anacron : la modification du 16 décembre 2025](https://salsa.debian.org/debian/anacron/-/commit/2ae4c0027845700e4ac8a9031c1804a0b318c8eb)
- [Dépôt Debian d'anacron : son annulation du 24 décembre 2026](https://salsa.debian.org/debian/anacron/-/commit/1a02eb9a1b1adfa23c789dfcfadab5324d498ad7)
- [Debian, historique du paquet anacron](https://tracker.debian.org/pkg/anacron/news/)
- [Salvatore Bonaccorso (Debian) sur oss-security : annonce du correctif](https://www.openwall.com/lists/oss-security/2026/12/24/20)
- [Michal Zalewski sur oss-security](https://www.openwall.com/lists/oss-security/2026/12/24/22)
- [Tenable : FAQ sur CVE-2026-159651, distributions touchées et corrigées](https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor)
- [NVD : CVE-2024-3094 (xz Utils)](https://nvd.nist.gov/vuln/detail/CVE-2024-3094)
