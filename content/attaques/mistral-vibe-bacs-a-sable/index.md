---
title: "Mistral AI : un intrus a eu accès à des bacs à sable de Vibe début novembre, les clients invités à changer leurs secrets"
coverTitle: "Mistral AI : Vibe"
coverKicker: "Intrusion · 27 décembre 2026"
date: 2026-12-27
format: "article"
showHero: False
tags: ["Mistral AI", "Vibe", "IA", "GitHub", "Secrets", "Fuite de données"]
summary: "Mistral AI a prévenu le 24 décembre des clients de Vibe qu'un tiers avait accédé, les 3 et 4 novembre, à des bacs à sable où tournent ses agents. L'entreprise ne sait pas ce qui a été copié et demande de révoquer les secrets qui ont pu s'y trouver."
authors:
  - "gabin"
---

Mistral AI a confirmé dimanche 27 décembre à l'AFP un « incident de sécurité » survenu début novembre. Un tiers a accédé à un nombre limité de bacs à sable de Vibe, les environnements temporaires où travaille son assistant de code et de bureautique. Seuls ceux créés les 3 et 4 novembre et actifs pendant l'attaque ont pu être atteints. Mistral dit avoir contenu l'accès « en quelques heures », révoqué les « identifiants systèmes volés » et fermé les bacs à sable concernés. La notification aux clients date du 24 décembre, selon l'AFP.

## Ce qui a pu être lu

Selon la documentation de Mistral, chaque session Vibe Code tourne dans son propre bac à sable, avec le dépôt cloné et un jeton GitHub qui peut pousser des commits et ouvrir des pull requests au nom de l'utilisateur. D'après le courriel aux clients, cité par The Hacker News, un bac à sable touché a pu contenir du code source, des fichiers envoyés à Vibe, l'historique des sessions, ainsi que les identifiants et secrets qui y auraient été stockés. « Nous ne pouvons pas confirmer précisément quelles données étaient présentes […] ni ce qui a été copié », écrit l'entreprise. Elle n'a dit ni comment l'intrus est entré ni combien de clients sont touchés, et n'a publié aucun avis de sécurité.

![Les étapes de l'incident des bacs à sable Vibe, du contenu d'une session à la notification des clients](bacs-a-sable.png)

## Des traces déjà effacées

Lire une copie déjà clonée ne laisse aucune trace chez GitHub, et les événements Git, dont les clonages, ne sont gardés que sept jours dans le journal d'audit des organisations GitHub Enterprise Cloud : ceux du début novembre avaient disparu bien avant le courriel de Mistral. La documentation de Mistral conseillait d'ailleurs de n'y exposer aucun secret de production.

![Extrait de la documentation de Mistral sur les identifiants accessibles depuis un bac à sable Vibe](doc-mistral-sandbox.png)
*La [documentation du bac à sable de Vibe Code](https://docs.mistral.ai/vibe/code/web/sandbox-environment), section « Credentials and access ».*

## Ce qu'il faut faire

Si vous avez lancé des tâches Vibe les 3 ou 4 novembre, révoquez et remplacez, auprès du service qui les a émis, tous les secrets que ces tâches ont pu utiliser : fermer le bac à sable ne les a pas invalidés. Revoyez les droits de l'application GitHub de Mistral et fouillez les journaux encore disponibles. Rien de public n'indique à ce jour qu'un jeton volé ait servi.

## Sources

- [Documentation de Mistral : environnement du bac à sable Vibe Code](https://docs.mistral.ai/vibe/code/web/sandbox-environment)
- [Documentation de Mistral : dépôts GitHub et permissions](https://docs.mistral.ai/vibe/code/web/github-repositories-permissions)
- [Avis de sécurité de Mistral AI](https://docs.mistral.ai/resources/security-advisories) (aucune entrée sur cet incident au 29 décembre)
- [Documentation de GitHub Enterprise Cloud : consulter le journal d'audit d'une organisation](https://docs.github.com/en/enterprise-cloud@latest/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) (rétention des événements Git)
- [BFM avec l'AFP, 28 décembre 2026](https://www.bfmtv.com/tech/cybersecurite/l-acces-non-autorise-de-tiers-a-ete-contenu-en-quelques-heures-le-champion-francais-de-l-ia-mistral-revele-avoir-ete-victime-d-un-incident-de-securite-en-novembre_AD-202612280157.html)
- [The Hacker News, 28 décembre 2026](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html) (extraits du courriel aux clients)
