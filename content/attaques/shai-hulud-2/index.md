---
title: "Shai-Hulud 2.0 : le ver npm revient, plus agressif"
coverTitle: "Shai-Hulud 2.0"
coverKicker: "npm · 24 novembre 2025"
date: 2025-11-24
showHero: False
tags: ["npm", "Supply chain", "Ver", "GitHub", "Bun"]
summary: "Deux mois après la première vague, le ver Shai-Hulud frappe à nouveau npm le 24 novembre 2025 : il s'exécute dès l'installation des paquets, vole les secrets des développeurs et, en dernier recours, efface leur dossier personnel. Plus de 25 000 dépôts GitHub ont été remplis de secrets volés."
authors:
    - "gabin"
---

Le 24 novembre au matin, une seconde vague du ver Shai-Hulud frappe npm. Des paquets de Zapier, PostHog, Postman et AsyncAPI sont piégés ; plus de 25 000 dépôts GitHub se remplissent de secrets volés, selon Wiz et Aikido. Datadog compte au total 796 paquets compromis. Le ver s'exécute dès l'installation d'un paquet, sur les postes comme en CI.

![La chaîne d'infection de Shai-Hulud 2.0](chaine-infection.png)

## Ce qui change par rapport à septembre

La vague de septembre utilisait un script de post-installation ; cette fois, un script `preinstall` ajouté au `package.json` lance le code dès `npm install`. Un fichier, `setup_bun.js`, installe le runtime Bun puis exécute `bun_environment.js`, le ver lui-même, probablement pour échapper à la surveillance de Node.js (Datadog). Les secrets volés — jetons npm et GitHub, clés AWS, GCP et Azure — sont publiés dans un dépôt GitHub public au nom aléatoire, décrit « Sha1-Hulud: The Second Coming ». Avec le jeton npm dérobé, le ver piège jusqu'à 100 paquets du mainteneur, contre 20 en septembre.

## Dernier recours : effacer le dossier personnel

Plus destructeur encore : sans jeton GitHub valide, le sien ou celui d'une autre victime, ni identifiants npm, le ver tente de détruire les fichiers du dossier personnel, en les écrasant avant de les supprimer (Datadog). Les secrets d'une victime peuvent atterrir sur le compte d'un inconnu : le ver réutilise les jetons dérobés à d'autres pour exfiltrer.

## Ce qu'il faut faire

Wiz recommande de :

- revenir à des versions de dépendances publiées avant le 21 novembre ;
- révoquer les jetons npm et GitHub ainsi que les clés cloud ;
- chercher des dépôts récents décrits « Shai-Hulud » dans ses organisations GitHub ;
- désactiver les scripts de cycle de vie (`preinstall`, `postinstall`) en CI/CD.

PostHog, l'une des victimes, raconte dans son post-mortem que tout est parti du jeton d'un bot GitHub, dérobé via une pull request malveillante des jours plus tôt. La vague arrive juste avant le 9 décembre, date à laquelle npm compte révoquer les anciens jetons « classic » (Aikido). Deux mois après une première vague qui avait touché plus de 500 paquets, le ver est bien revenu.

## Sources

- [Aikido : seconde vague, paquets touchés et différences avec septembre](https://www.aikido.dev/blog/shai-hulud-strikes-again-hitting-zapier-ensdomains)
- [Wiz : ampleur de la campagne, chronologie et recommandations](https://www.wiz.io/blog/shai-hulud-2-0-ongoing-supply-chain-attack)
- [Datadog Security Labs : analyse du code du ver](https://securitylabs.datadoghq.com/articles/shai-hulud-2.0-npm-worm/)
- [PostHog : post-mortem de l'entreprise touchée](https://posthog.com/blog/nov-24-shai-hulud-attack-post-mortem)
