---
title: "Clés d'API sur GitHub : 23,8 millions de secrets publiés par erreur en 2024"
coverTitle: "Secrets sur GitHub"
coverKicker: "23,8 millions en 2024"
date: 2025-08-04
showHero: false
tags: ["GitHub", "Secrets", "DevSecOps", "API"]
summary: "Clés OpenAI, jetons AWS, mots de passe de bases de données : des millions de secrets atterrissent chaque année dans des dépôts publics, où des robots les ramassent en quelques minutes."
authors:
  - "lucas"
---

Selon le rapport *State of Secrets Sprawl 2025* de GitGuardian, 23,8 millions de nouveaux secrets ont été publiés dans des dépôts GitHub publics en 2024, soit 25 % de plus que l'année précédente. Environ 4,6 % des dépôts publics en contiennent au moins un. Et le plus inquiétant : 70 % des secrets détectés en 2022 étaient toujours valides deux ans plus tard.

## Comment ils arrivent là

Les erreurs sont toujours les mêmes :

- un fichier `.env` ou `config.yml` oublié dans le `.gitignore` ;
- une clé collée « temporairement » dans le code pour tester, puis commitée ;
- un dépôt privé passé en public sans nettoyer l'historique (supprimer le fichier dans un nouveau commit ne suffit pas, il reste dans l'historique) ;
- un secret copié dans une issue, un log ou une capture d'écran.

## Qui les récupère

Des robots surveillent en continu les nouveaux commits publics. Une clé d'API de service d'IA est particulièrement recherchée : elle permet d'utiliser des modèles payants aux frais du propriétaire, parfois revendue ou partagée via des proxys. Une clé AWS sert plutôt à lancer des machines de minage ou à fouiller les données du compte. Dans tous les cas, la facture arrive chez celui qui a publié la clé.

## Comment s'en protéger

- **Ne jamais mettre de secret dans le code.** Les variables d'environnement et un gestionnaire de secrets (Vault, AWS Secrets Manager, Doppler…) servent à ça.
- **Bloquer avant la publication.** GitHub propose la *push protection*, qui refuse un push contenant un secret reconnu. Des outils comme Gitleaks ou TruffleHog peuvent tourner en hook pre-commit et dans la CI.
- **Révoquer, pas seulement supprimer.** Un secret publié, même quelques minutes, doit être considéré comme compromis : on le révoque et on en génère un nouveau. Réécrire l'historique Git ne sert à rien si la clé a déjà été copiée.
- **Limiter les dégâts possibles.** Des clés avec des droits minimaux et un plafond de dépenses chez le fournisseur réduisent la casse le jour où une fuite arrive.

## Sources

- [State of Secrets Sprawl 2025 (GitGuardian)](https://www.gitguardian.com/state-of-secrets-sprawl-report-2025)
- [Push protection (documentation GitHub)](https://docs.github.com/fr/code-security/secret-scanning/push-protection-for-repositories-and-organizations)
