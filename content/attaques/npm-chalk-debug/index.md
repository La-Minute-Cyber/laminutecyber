---
title: "npm : chalk, debug et 16 autres paquets piégés après le phishing de leur mainteneur"
coverTitle: "chalk et debug piégés"
coverKicker: "npm · 8 septembre 2025"
date: 2025-09-08
showHero: False
tags: ["npm", "Supply chain", "Phishing", "JavaScript"]
summary: "Un faux e-mail du support npm a suffi à prendre le compte d'un mainteneur. Pendant environ deux heures, 18 paquets téléchargés près de 2,7 milliards de fois par semaine ont embarqué un code qui détourne les transactions en cryptomonnaie."
authors:
    - "gabin"
---

Le 8 septembre, Josh Junon, qui maintient notamment `chalk` et `debug`, a reçu un e-mail de `support@npmjs.help` lui demandant de mettre à jour sa double authentification. Le domaine avait été enregistré trois jours plus tôt. Une fois son compte récupéré, l'attaquant a publié des versions piégées de 18 paquets. Aikido Security les a repérées à 13 h 16 UTC, et le mainteneur a confirmé la compromission deux heures plus tard.

![Téléchargements hebdomadaires des 18 paquets compromis](telechargements.png)

Ces paquets sont rarement installés directement : ce sont des dépendances de dépendances, présentes dans une grande partie des projets JavaScript. JFrog estime que les versions piégées ont été téléchargées plus de 2,5 millions de fois avant leur retrait.

## Ce que faisait le code

Le code ajouté ne s'active que dans un navigateur. Il intercepte `fetch`, `XMLHttpRequest` et les portefeuilles comme MetaMask, repère les adresses de cryptomonnaies et les remplace par des adresses de l'attaquant qui leur ressemblent. Il peut aussi modifier une transaction juste avant sa signature : l'interface affiche le bon destinataire, mais l'argent part ailleurs.

Les outils en ligne de commande et les serveurs Node.js ne sont pas concernés. Le risque porte sur les applications web construites ce jour-là, qui ont pu embarquer le code dans leur bundle.

![Avis GitHub pour debug 4.4.2](avis-github.png)
*L'avis [CVE-2025-59144](https://github.com/advisories/GHSA-4x49-vf9v-38px) publié par le mainteneur sur GitHub.*

## Ce qu'il faut faire

- Chercher dans les `package-lock.json` et `yarn.lock` les versions listées par Aikido (par exemple `debug@4.4.2` ou `chalk@5.6.1`), y compris dans les miroirs npm internes.
- Reconstruire tout bundle front-end produit le 8 septembre.
- Côté mainteneurs, passer à une double authentification par clé de sécurité ou passkey. Liée au vrai domaine, elle n'aurait pas fonctionné sur `npmjs.help`.

Le même attaquant a touché un second compte dans la foulée, celui du paquet `duckdb`. Une semaine plus tard, npm faisait face à une attaque d'un autre genre : un ver capable de se republier tout seul.

## Sources

- [Aikido Security : analyse et liste des paquets](https://www.aikido.dev/blog/npm-debug-and-chalk-packages-compromised)
- [Avis GitHub CVE-2025-59144 (debug)](https://github.com/advisories/GHSA-4x49-vf9v-38px)
- [Ticket du dépôt debug, avec les messages du mainteneur](https://github.com/debug-js/debug/issues/1005)
- [JFrog : téléchargements des versions compromises et paquet duckdb](https://jfrog.com/blog/new-compromised-packages-in-largest-npm-attack-in-history/)
