---
title: "« 16 milliards d'identifiants » : une compilation de logs d'infostealers, pas une fuite géante"
coverTitle: "16 milliards ?"
coverKicker: "Infostealers"
date: 2025-06-27
showHero: False
tags: ["Fuite de données", "Infostealers", "Mots de passe"]
summary: "Cybernews dit avoir trouvé 30 bases totalisant 16 milliards d'identifiants. Le chiffre a fait le tour des médias, mais il recouvre surtout des doublons et des données issues de postes infectés."
authors:
  - "lucas"
---

Le 18 juin, Cybernews a annoncé avoir trouvé depuis le début de l'année 30 bases de données exposées en ligne, contenant de quelques dizaines de millions à plus de 3,5 milliards d'enregistrements chacune. Au total, 16 milliards d'identifiants, présentés comme « la plus grande fuite de l'histoire ». Le chiffre a été repris partout, souvent accompagné de logos de Google, Apple ou Facebook.

<img src="image001.png" alt="Liste des 30 bases recensées par Cybernews" style="width: 300px; height: auto; max-width: 100%;">

*Les 30 bases recensées et leur taille. Source : Cybernews.*

## D'où viennent ces données

Personne n'a piraté Google, Apple ou Facebook. Les enregistrements suivent le format typique des infostealers : une URL, un identifiant, un mot de passe, parfois des cookies de session. Ces logiciels malveillants volent ce qui est enregistré dans le navigateur d'un ordinateur infecté, par exemple après le téléchargement d'un logiciel piraté. Les logs sont ensuite revendus, échangés et recompilés, puis se retrouvent parfois dans des espaces de stockage mal protégés.

## Pourquoi le chiffre trompe

- Les mêmes identifiants apparaissent dans plusieurs bases, et plusieurs fois dans une même base. Cybernews reconnaît lui-même qu'il est impossible de dire combien de personnes sont concernées.
- Rien ne prouve que les données sont récentes. BleepingComputer rappelle que des milliers d'archives de ce type circulent librement depuis des années.
- Les cas passés invitent à la prudence : sur les 2,7 milliards d'enregistrements de la fuite National Public Data en 2024, seuls 134 millions étaient uniques.

## Ce qu'il faut retenir

Le risque individuel ne vient pas de cette « méga-fuite », il existait déjà avant : un mot de passe réutilisé finira tôt ou tard dans un de ces fichiers. Les réflexes restent les mêmes : un mot de passe différent par site (avec un gestionnaire), la double authentification sur les comptes importants, et un œil sur [Have I Been Pwned](https://haveibeenpwned.com). Les cookies de session volés par les infostealers peuvent contourner la double authentification. Ce qui protège vraiment, c'est d'éviter d'infecter sa machine.

## Sources

- [L'article de Cybernews](https://cybernews.com/security/billions-credentials-exposed-infostealers-data-leak/)
- [L'analyse critique de BleepingComputer](https://www.bleepingcomputer.com/news/security/no-the-16-billion-credentials-leak-is-not-a-new-data-breach/)
