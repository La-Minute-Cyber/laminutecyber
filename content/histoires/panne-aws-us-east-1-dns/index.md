---
title: "Panne AWS : un enregistrement DNS vide fait tomber une partie du web"
coverTitle: "Panne DNS chez AWS"
coverKicker: "us-east-1 · 20 octobre 2025"
date: 2025-10-20
showHero: false
tags: ["AWS", "DNS", "DynamoDB", "Cloud", "Résilience"]
summary: "Dans la nuit du 19 au 20 octobre, un défaut dans l'automatisation DNS de DynamoDB a coupé les nouvelles connexions à la base de données d'AWS dans sa région us-east-1, avec des effets en cascade sur de nombreux services et sites. Pas une attaque : une course entre deux automates."
authors:
  - "gabin"
---

Dans la nuit du 19 au 20 octobre, une panne dans la région us-east-1 d'AWS (Virginie du Nord) a perturbé une partie du web pendant une quinzaine d'heures : Snapchat, Fortnite, Signal, les sonnettes Ring, selon l'Associated Press. Ce n'était pas une attaque : un défaut DNS de DynamoDB a vidé l'enregistrement de son point d'accès régional, coupant toute nouvelle connexion.

![Chronologie de la panne AWS des 19-20 octobre 2025 en région us-east-1](chronologie.png)

## Une course entre deux automates

DynamoDB maintient des centaines de milliers d'enregistrements DNS, mis à jour par un planificateur et des exécuteurs redondants via Route 53. Un exécuteur ralenti a appliqué un plan ancien par-dessus un plus récent ; le nettoyage a supprimé ce plan, emportant toutes les adresses IP de dynamodb.us-east-1.amazonaws.com, et l'état incohérent a bloqué les mises à jour suivantes. Il a fallu une intervention manuelle. AWS a identifié la cause à 0 h 38 et restauré les enregistrements à 2 h 25, heure de la côte ouest.

## Trois vagues de perturbations

La panne de DynamoDB (23 h 48 à 2 h 40) a été suivie de deux autres vagues. Les lancements d'instances EC2 ont échoué de 2 h 25 à 10 h 36, le gestionnaire des serveurs physiques ne parvenant plus à renouveler ses baux, qui dépend de DynamoDB. De 5 h 30 à 14 h 09, des répartiteurs de charge ont connu des erreurs de connexion. Lambda, Fargate et la console de connexion ont aussi été touchés ; fin de l'événement à 14 h 20 selon AWS. Cloudflare a mesuré jusqu'à 17 % de réponses en erreur 5xx sur le trafic vers des origines dans us-east-1 (8 h UTC) — la barre rouge du graphique.

## Ce que ça montre

Les clients aux tables globales ont pu interroger leurs réplicas dans d'autres régions, avec un retard de réplication. AWS a désactivé dans le monde entier l'automatisation incriminée le temps de la corriger. La leçon : cartographier ses dépendances à une région, y compris héritées de services managés, et tester ce qui reste utilisable quand elle tombe. Un mois plus tard, Cloudflare tombait en panne à cause d'un fichier de configuration trop gros, là encore sans attaque.

## Sources

- [Post-mortem AWS : disruption de DynamoDB en us-east-1](https://aws.amazon.com/message/101925/)
- [Page d'Amazon sur l'incident](https://www.aboutamazon.com/news/aws/aws-service-disruptions-outage-update)
- [Cloudflare : bilan des perturbations internet du T4 2025](https://blog.cloudflare.com/q4-2025-internet-disruption-summary/)
- [Associated Press : services touchés (via PBS NewsHour)](https://www.pbs.org/newshour/nation/amazon-cloud-computing-outage-disrupts-snapchat-ring-and-many-other-online-services)
- [Cloudflare : post-mortem de la panne du 18 novembre 2025](https://blog.cloudflare.com/18-november-2025-outage/)
