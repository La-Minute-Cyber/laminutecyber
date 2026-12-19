---
title: "Panne Cloudflare : un fichier de configuration trop gros fait tomber une partie du web"
coverTitle: "Panne Cloudflare"
coverKicker: "18 novembre 2025"
date: 2025-11-18
showHero: false
tags: ["Cloudflare", "Panne", "Bot Management", "ClickHouse", "Résilience"]
summary: "Le 18 novembre 2025, un fichier de configuration gonflé par une requête de base de données a fait paniquer le proxy de Cloudflare et rendu une partie du web inaccessible pendant plusieurs heures. Pas une attaque : la pire panne de l'entreprise depuis 2019."
authors:
  - "gabin"
---

Le 18 novembre 2025, à partir de 11 h 20 UTC, le réseau de Cloudflare n'a plus délivré une partie de son trafic : les visiteurs de sites clients voyaient une page d'erreur. Pas une cyberattaque, affirme le post-mortem publié le jour même : un fichier de configuration du système de détection de robots a gonflé et fait paniquer le proxy. C'est la pire panne de Cloudflare depuis 2019.

![Schéma en cinq étapes : du changement de permissions sur ClickHouse aux erreurs 5xx](mecanisme.png)

## Un fichier qui double de taille

Ce fichier alimente le modèle de Bot Management, qui score chaque requête pour repérer les robots. Régénéré toutes les cinq minutes sur un cluster ClickHouse, il est propagé à tout le réseau. À 11 h 05, un changement de permissions a fait renvoyer des lignes en double à cette requête, qui interroge les métadonnées sans filtrer sur le nom de la base. Le fichier a doublé de taille et dépassé la limite de 200 « features » fixée dans le proxy (environ 60 en usage normal) : le module a paniqué, d'où les erreurs 5xx.

![Extrait du post-mortem de Cloudflare](post-mortem.png)
*Extrait du [post-mortem publié par Cloudflare](https://blog.cloudflare.com/18-november-2025-outage/) le jour de la panne.*

## Des erreurs qui allaient et venaient

Le cluster étant mis à jour progressivement, fichiers sains et défectueux alternaient : le réseau guérissait puis rechutait, faisant d'abord croire à une attaque DDoS — la page de statut était tombée par coïncidence. Sur le nouveau proxy (FL2), les clients voyaient des erreurs 5xx ; sur l'ancien (FL), tout le trafic recevait un score de bot nul. Turnstile, Workers KV, Access et le tableau de bord ont été touchés. À 14 h 24, Cloudflare a arrêté la propagation du fichier ; une version saine déployée, le trafic principal est revenu à 14 h 30, et tout était normal à 17 h 06.

## Ce que ça montre

Un mois plus tôt, AWS était tombé en panne à cause d'un automatisme DNS ; ici, un changement de permissions a suffi. Cloudflare a depuis lancé un plan « Code Orange » pour soumettre ses configurations à des déploiements contrôlés comme ses mises à jour logicielles, alors qu'elles atteignent 90 % de ses serveurs en quelques secondes. Le 5 décembre, une seconde panne a touché 28 % des applications derrière Cloudflare pendant environ 25 minutes : le chantier est loin d'être fini.

## Sources

- [Post-mortem Cloudflare du 18 novembre 2025](https://blog.cloudflare.com/18-november-2025-outage/)
- [Code Orange: Fail Small, plan de résilience de Cloudflare](https://blog.cloudflare.com/fail-small-resilience-plan/)
- [Bilan des perturbations internet du T4 2025 (Cloudflare)](https://blog.cloudflare.com/q4-2025-internet-disruption-summary/)
