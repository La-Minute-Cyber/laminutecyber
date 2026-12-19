---
title: "Shift left : intégrer la sécurité dès le développement, sans tout mettre sur le dos des devs"
coverTitle: "Shift left"
date: 2025-07-28
showHero: true
tags: ["Shift Left", "DevSecOps", "CI/CD", "Sécurité applicative"]
summary: "Le shift left consiste à déplacer les contrôles de sécurité au plus tôt dans le cycle de développement. Ce que ça recouvre concrètement, et les pièges à éviter."
authors:
  - "gabin"
---

Sur une frise qui va de la conception à la production, « shift left » veut dire déplacer la sécurité vers la gauche : la traiter pendant la conception et l'écriture du code, plutôt qu'avec un pentest juste avant la mise en production, ou pire, après un incident.

L'argument est simple : une faille trouvée pendant une revue de code se corrige en quelques minutes par la personne qui vient de l'écrire. La même faille trouvée en production demande d'investiguer, de patcher en urgence, de redéployer, et parfois de gérer une fuite de données.

## Ce que ça recouvre concrètement

**Dès la conception.** Une modélisation des menaces légère sur les fonctionnalités sensibles (authentification, paiement, gestion des droits) : qu'est-ce qui peut mal tourner, qui peut faire quoi.

**Dans l'éditeur et la revue de code.** Des règles de code sécurisé connues de l'équipe (l'OWASP Top 10 est un bon point de départ) et des outils qui remontent les problèmes là où le développeur travaille.

**Dans la CI/CD**, des contrôles automatiques à chaque merge request :

- **SCA** (analyse des dépendances) : repérer les bibliothèques open source qui ont des vulnérabilités connues ;
- **SAST** (analyse statique) : chercher dans le code les motifs dangereux, comme une injection SQL ou un secret en dur ;
- **détection de secrets** : bloquer les clés et mots de passe avant qu'ils n'arrivent dans le dépôt ;
- **DAST** (tests dynamiques) : attaquer l'application ou l'API déployée en préproduction, pour trouver ce que l'analyse du code ne voit pas, comme les problèmes de contrôle d'accès.

## Les pièges

**Noyer les équipes sous les alertes.** Un scanner qui remonte 400 résultats dont 380 faux positifs sera vite ignoré. Mieux vaut peu de règles, fiables, qui bloquent vraiment, que des tableaux de bord que personne ne regarde.

**Transférer toute la responsabilité aux développeurs.** Le shift left ne remplace pas une équipe sécurité. Il change son rôle : elle choisit et règle les outils, définit ce qui bloque un merge, forme et accompagne (les *security champions* dans chaque équipe aident beaucoup), et garde les tests plus poussés, comme les pentests, pour ce que l'automatisation ne couvre pas.

**Oublier la droite.** Les contrôles en amont ne dispensent pas de surveiller la production. Les deux se complètent.

## Pour aller plus loin

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP SAMM, modèle de maturité de la sécurité logicielle](https://owaspsamm.org/)
- [Pourquoi le shift left testing (Escape)](https://escape.tech/blog/why-does-devops-recommend-shift-left-testing-principles/)
