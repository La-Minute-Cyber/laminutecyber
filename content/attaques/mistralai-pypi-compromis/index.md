---
title: "PyPI : le paquet mistralai de Mistral AI piégé pendant trois heures"
coverTitle: "mistralai piégé"
coverKicker: "PyPI · 12 mai 2026"
date: 2026-05-18
showHero: False
tags: ["PyPI", "Supply chain", "Mistral AI", "Python", "Ver"]
summary: "Dans la nuit du 11 au 12 mai 2026, la version 2.4.6 du client Python officiel de Mistral AI est restée environ trois heures sur PyPI avec un code qui s'exécutait à l'import sous Linux. L'attaque appartient à la campagne du ver Mini Shai-Hulud, partie de la compromission de TanStack."
authors:
    - "gabin"
---

Dans la nuit du 11 au 12 mai, la version 2.4.6 de `mistralai`, le client Python de Mistral AI, a été publiée sur PyPI avec du code malveillant, puis retirée trois heures plus tard. Sous Linux, `import mistralai` lançait une charge utile téléchargée depuis une IP en dur. L'attaque s'inscrit dans la campagne « Mini Shai-Hulud ».

![Chronologie de la compromission du paquet mistralai, du 11 au 18 mai 2026](chronologie.png)

## Ce que faisait le code

Une fonction ajoutée à `src/mistralai/client/__init__.py` se déclenchait à l'import, sous Linux seulement : elle copiait `transformers.pyz` depuis `83.142.209.194` vers `/tmp` et l'exécutait en arrière-plan. Microsoft, qui a analysé la charge utile, décrit un voleur d'identifiants épargnant les systèmes russophones, avec une option destructive géo-ciblée : une chance sur six d'effacer le disque si la machine semble en Israël ou en Iran. Installer le paquet ne suffisait pas : c'est l'import qui activait le code.

## D'où vient l'attaque

Le ver est parti de TanStack : le 11 mai, entre 19 h 20 et 19 h 26 UTC, 84 versions piégées de 42 paquets `@tanstack/*` ont été publiées via une pull request malveillante, un cache GitHub Actions empoisonné et un jeton OIDC volé en mémoire du runner. Il vole les secrets d'intégration continue, puis republie les paquets des mainteneurs compromis. C'est ainsi que `mistralai` 2.4.6 est apparu sur PyPI, hors du pipeline de release du dépôt, ainsi que les paquets npm de Mistral (dropper cassé, sans effet). Des chercheurs attribuent la campagne au groupe TeamPCP, qui la revendique.

![Avis de sécurité MAI-2026-002 publié par Mistral](avis-mistral.png)
*L'[avis MAI-2026-002](https://docs.mistral.ai/resources/release-notes/mai-2026-002-tanstack-supply-chain-attack-mistral-sdk) de Mistral, publié le 12 mai 2026.*

## Ce qu'il faut faire

- Vérifier la version installée (`pip show mistralai`) et chercher `2.4.6` dans les lockfiles.
- Sous Linux, chercher `/tmp/transformers.pyz`, la variable `MISTRAL_INIT` et des connexions vers `83.142.209.194`.
- Épingler `mistralai` à 2.4.5 ou avant ; traiter tout poste ayant importé la 2.4.6 comme compromis : rotation des identifiants, revue des journaux depuis le 12 mai à 0 h 05 UTC.

Mistral a clôturé son investigation le 14 mai : un poste de développeur affecté, sans atteinte à son infrastructure. Les paquets npm piégés portaient des attestations SLSA valides : un attaquant qui exécutait du code dans GitHub Actions pouvait les générer lui-même.

## Sources

- [Avis Mistral MAI-2026-002](https://docs.mistral.ai/resources/release-notes/mai-2026-002-tanstack-supply-chain-attack-mistral-sdk)
- [Avis GitHub GHSA-wx9m-wx4f-4cmg (paquet PyPI)](https://github.com/mistralai/client-python/security/advisories/GHSA-wx9m-wx4f-4cmg)
- [Avis GitHub GHSA-jgg6-4rpr-wfh7 (paquets npm)](https://github.com/mistralai/client-ts/security/advisories/GHSA-jgg6-4rpr-wfh7)
- [Issue #523 du dépôt client-python, rapport public du backdoor](https://github.com/mistralai/client-python/issues/523)
- [Postmortem de TanStack](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem)
- [Microsoft Threat Intelligence, 12 mai 2026](https://x.com/MsftSecIntel/status/2054041471280423424)
- [Socket : la campagne Mini Shai-Hulud](https://socket.dev/blog/tanstack-npm-packages-compromised-mini-shai-hulud-supply-chain-attack)
- [StepSecurity : la nouvelle vague du ver](https://www.stepsecurity.io/blog/mini-shai-hulud-is-back-a-self-spreading-supply-chain-attack-hits-the-npm-ecosystem)
- [Wiz : analyse de la campagne](https://www.wiz.io/blog/mini-shai-hulud-strikes-again-tanstack-more-npm-packages-compromised)
