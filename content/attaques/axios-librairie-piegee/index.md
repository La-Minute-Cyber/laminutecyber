---
title: "axios : la librairie HTTP piégée pendant trois heures"
coverTitle: "axios piégé"
coverKicker: "npm · 31 mars 2026"
date: 2026-04-03
showHero: False
tags: ["npm", "Supply chain", "JavaScript", "RAT", "Axios"]
summary: "Le 31 mars 2026, deux versions malveillantes d'axios, la librairie HTTP la plus téléchargée de JavaScript, sont publiées pendant environ trois heures via le compte npm volé de son mainteneur. Chaque installation lançait un cheval de Troie d'accès à distance sur macOS, Windows et Linux."
authors:
    - "gabin"
---

Le 31 mars à 00 h 21 UTC, axios 1.14.1 est publié sur npm depuis le compte volé de son mainteneur, suivi 39 minutes plus tard par la 0.30.4. Pendant environ trois heures, installer l'une de ces versions de la librairie HTTP la plus utilisée en JavaScript — plus de 100 millions de téléchargements chaque semaine — exécutait un cheval de Troie d'accès à distance (RAT) sur macOS, Windows et Linux, avant leur retrait par npm.

![La chaîne d'attaque contre axios](chaine-attaque.png)

## Un compte volé après deux semaines de manipulation

L'attaque vise le mainteneur, pas le code. Selon Datadog, pendant deux semaines, l'attaquant usurpe le fondateur d'une entreprise — faux Slack, faux profils LinkedIn — puis, lors d'une réunion Microsoft Teams, pousse le mainteneur à installer une « mise à jour » qui est un RAT volant ses identifiants npm. Les versions piégées sortent de son compte, sans passer par GitHub Actions. Le compte était protégé par double authentification ; Datadog ne documente pas comment celle-ci a été contournée.

## Une dépendance leurre qui efface ses traces

Les deux versions ajoutent `plain-crypto-js`, un typosquat de `crypto-js` jamais importé par axios. Son script de post-installation télécharge un payload par système, puis s'efface en restaurant un `package.json` propre : rien ne reste visible dans `node_modules`. Le malware contacte son serveur de contrôle toutes les 60 secondes. Google attribue l'attaque à UNC1069, un groupe nord-coréen actif depuis au moins 2018, sur la base du backdoor WAVESHAPER.V2. Datadog note des bugs qui limitent l'efficacité des payloads Windows et Linux.

## Ce qu'il faut faire

- Chercher `axios@1.14.1`, `axios@0.30.4` ou `plain-crypto-js` dans les `package-lock.json` et `yarn.lock`.
- Rétrograder en **axios 1.14.0** (ou 0.30.3) et supprimer `node_modules/plain-crypto-js/`.
- Sur chaque machine concernée, changer tous les secrets, y compris ceux injectés en CI, et vérifier les connexions vers `sfrclak.com` et `142.11.206.73` (port 8000).

Les premières alertes de la communauté ont été supprimées par l'attaquant ; un collaborateur du projet a contacté npm directement. Aucune détection automatisée n'était en place.

## Sources

- [Post-mortem du mainteneur axios (GitHub), 2 avril 2026](https://github.com/axios/axios/issues/10636)
- [Datadog Security Labs : analyse de la chaîne d'attaque, 31 mars 2026, mis à jour le 3 avril](https://securitylabs.datadoghq.com/articles/axios-npm-supply-chain-compromise/)
- [Google Threat Intelligence Group : attribution à UNC1069](https://cloud.google.com/blog/topics/threat-intelligence/north-korea-threat-actor-targets-axios-npm-package)
- [StepSecurity : timeline forensique et détection](https://www.stepsecurity.io/blog/axios-compromised-on-npm-malicious-versions-drop-remote-access-trojan)
