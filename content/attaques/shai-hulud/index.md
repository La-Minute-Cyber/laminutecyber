---
title: "Shai-Hulud, le premier ver qui se propage tout seul sur npm"
coverTitle: "Shai-Hulud"
coverKicker: "npm · 15 septembre 2025"
date: 2025-09-15
showHero: False
tags: ["npm", "Supply chain", "Ver", "GitHub", "CrowdStrike"]
summary: "Une semaine après chalk et debug, un ver baptisé Shai-Hulud vole les secrets des développeurs et republie leurs propres paquets avec son code. Plus de 500 paquets sont touchés, dont certains de CrowdStrike."
authors:
    - "gabin"
---

Le 15 septembre, StepSecurity signale des versions malveillantes de `@ctrl/tinycolor`, un paquet téléchargé plus de deux millions de fois par semaine, et d'une quarantaine d'autres. Le lendemain, Socket en recense chez CrowdStrike. Le 23 septembre, la CISA publie une alerte : plus de 500 paquets sont compromis.

![Le cycle de propagation de Shai-Hulud](propagation.png)

## Un ver, pas un simple paquet piégé

Lors de l'attaque contre chalk et debug, un humain avait volé un compte puis publié des versions piégées. Shai-Hulud automatise tout. À l'installation, un script de 3,6 Mo lance TruffleHog, un outil légitime de recherche de secrets, sur toute la machine. Il récupère les jetons npm et GitHub ainsi que les clés AWS, GCP et Azure.

Les secrets partent vers une adresse webhook.site et sont publiés, encodés en base64, dans un dépôt GitHub public nommé « Shai-Hulud » créé sur le compte de la victime. Le ver ajoute aussi un workflow GitHub Actions, `shai-hulud-workflow.yml`, qui exfiltre les secrets de chaque dépôt accessible. Wiz a observé des dépôts privés d'entreprise rendus publics avec le suffixe `-migration`.

Enfin, avec le jeton npm volé, il cherche jusqu'à 20 paquets du même mainteneur et les republie avec son code. Chaque développeur infecté devient un nouveau point de départ.

![Alerte de la CISA du 23 septembre](alerte-cisa.png)
*L'[alerte de la CISA](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem) du 23 septembre 2025.*

## Ce qu'il faut faire

La CISA recommande de :

- passer en revue les dépendances et revenir à des versions publiées avant le 16 septembre ;
- changer tous les identifiants des développeurs et des pipelines de CI ;
- chercher un dépôt « Shai-Hulud », une branche `shai-hulud` ou le workflow ci-dessus dans les organisations GitHub ;
- bloquer les connexions sortantes vers `webhook.site` ;
- imposer une double authentification résistante au phishing sur GitHub et npm.

GitHub a annoncé dans la foulée un plan pour durcir la publication sur npm. Le ver est revenu en novembre, dans une version plus agressive.

## Sources

- [Alerte de la CISA](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem)
- [StepSecurity : analyse technique](https://www.stepsecurity.io/blog/ctrl-tinycolor-and-40-npm-packages-compromised)
- [Wiz : dépôts exposés et migrations forcées](https://www.wiz.io/blog/shai-hulud-npm-supply-chain-attack)
- [Socket : paquets CrowdStrike touchés](https://socket.dev/blog/ongoing-supply-chain-attack-targets-crowdstrike-npm-packages)
- [GitHub : plan pour sécuriser la chaîne npm](https://github.blog/security/supply-chain-security/our-plan-for-a-more-secure-npm-supply-chain/)
