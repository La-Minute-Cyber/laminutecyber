---
title: "HashiCorp HCP Terraform : anatomie d’une alerte supply chain"
coverTitle: "Alerte chez HashiCorp"
coverKicker: "HCP Terraform · décembre 2026"
date: 2026-12-17
format: "dossier"
featured: true
featuredOrder: 1
showHero: False
tags: ["HashiCorp", "HCP Terraform", "Supply chain", "CI/CD", "Terraform", "Jetons API"]
summary: "HashiCorp a suspendu HCP Terraform après une activité malveillante sur sa CI et un usage suspect de jetons clients. Au 17 décembre, l’entreprise ne trouve aucune preuve d’accès aux données clientes par compromission de la plateforme ; les clients notifiés sont invités à mener leurs investigations."
authors:
    - "gabin"
---

Le 5 décembre, HashiCorp détecte une activité malveillante sur ses systèmes d’intégration continue, avec exposition d’identifiants d’automatisation internes. Quatre jours plus tard, l’entreprise suspend HCP Terraform après avoir aussi repéré un usage potentiellement malveillant de jetons d’API dans un petit sous-ensemble d’organisations clientes. Le 17 décembre, elle affirme n’avoir trouvé aucune preuve d’accès aux données clientes par une compromission de la plateforme ou de ses systèmes cryptographiques. Ce dossier distingue ce qui est établi, ce qui reste incertain et les vérifications à mener.

## Deux chemins d’attaque, une suspension préventive

HashiCorp décrit deux chemins d’attaque qui se chevauchent dans le temps. Le premier concerne ses systèmes d’intégration continue (CI) internes. Le second est un usage potentiellement malveillant de jetons d’API dans un petit sous-ensemble d’organisations utilisatrices de HCP Terraform. Les clients concernés ont été prévenus pour mener leurs propres investigations.

Au départ, l’entreprise ne peut pas exclure un lien entre ces deux activités. Elle décide donc de suspendre HCP Terraform pour « prioriser la sécurité des clients », selon sa formulation. Le 11 décembre, elle confirme qu’un petit sous-ensemble de clients est impacté et que ces clients ont été notifiés directement, sans donner leur nombre ni leur identité.

![Les deux chemins d’attaque et les conclusions du 17 décembre](chemins-attaque.png)

Les produits auto-hébergés ou installés sur site — Vault, Terraform, Packer, Boundary, Consul et Nomad — sont déclarés hors du périmètre de cet accès non autorisé et non impactés. Cette précision compte : l’alerte concerne la plateforme cloud HCP Terraform, pas une compromission générale de tous les produits HashiCorp.

## La chronologie de la crise

- **5 décembre** : détection de l’activité malveillante sur la CI interne et exposition d’identifiants d’automatisation.
- **7 décembre, 18 h 51 UTC** : premier bulletin public. HashiCorp restreint préventivement les nouvelles versions et recommande de revoir les journaux, d’épingler les dépendances Terraform, d’utiliser les canaux officiels et d’éviter temporairement les mises à jour automatisées.
- **8 décembre, 21 h 49 UTC** : aucune preuve de compromission ou d’exfiltration de la clé de signature Signore1. La revue des signatures couvre alors le 4 au 8 décembre ; l’investigation globale se poursuit.
- **9 décembre, 16 h 13 UTC** : accès non autorisé identifié dans HCP Terraform et suspension du service pour confinement.
- **11 décembre, 18 h 25 UTC** : confirmation qu’un petit sous-ensemble de clients est impacté et que ces clients ont été notifiés. Les services restent suspendus.
- **14 décembre, 19 h 31 UTC** : préparation de la restauration et futur réarmement des opérations par les clients. L’horaire annoncé est une estimation, pas la restauration effective.
- **15 décembre, 5 h 33 UTC** : restauration complète de HCP Terraform. La fonction `auto-apply` est désactivée sur tous les runs et workspaces ; le bulletin demande à chaque client de réactiver « auto approve » à sa discrétion.
- **17 décembre, 20 h 22 UTC** : HashiCorp annonce la fin de son investigation sur l’accès aux données clientes et publie ses conclusions sur les jetons et la plateforme.

## Ce que les vérifications ont établi

Le 15 décembre, HashiCorp indique n’avoir trouvé aucune preuve que ses clés de signature ont été compromises ou exfiltrées. Sa revue de l’activité de signature ne recense aucune signature de version réussie non autorisée **du 4 au 12 décembre**. Cette période est plus large que celle du 4 au 8 décembre annoncée une semaine plus tôt.

L’entreprise dit aussi avoir examiné les commits et merges identifiés sur les branches principales et de publication, ainsi que les journaux GitHub Actions et les workflows. Elle ne trouve aucune preuve que les versions publiées ont été compromises. Les versions HashiCorp qu’elle liste — Vault, Terraform, Packer, Boundary, Consul, Nomad, Vagrant, providers Terraform, plugins Vault, images de conteneurs et paquets de distribution — sont vérifiées authentiques. Les canaux officiels qu’elle a examinés ne montrent pas non plus de preuve d’altération.

Le périmètre reste important : les providers tiers, communautaires et partenaires qui ne sont ni maintenus ni publiés par HashiCorp ne participent pas à ses processus de CI et de signature. Ils sont donc hors du périmètre de ces vérifications.

## Les jetons clients : ce que le bulletin dit vraiment

Le 17 décembre, HashiCorp conclut que les jetons d’API concernés ont été utilisés **dans le cadre de leurs permissions existantes**. L’entreprise explique que ces jetons sont générés en mémoire, retournés aux utilisateurs et jamais persistés. L’authentification repose sur des hashes HMAC-SHA512 à sens unique, qui ne permettent pas de retrouver le jeton original à partir de l’empreinte stockée.

Ces éléments n’effacent ni l’activité malveillante décrite ni l’alerte adressée à certains clients. HashiCorp a bien décrit un usage potentiellement malveillant de jetons dans un petit sous-ensemble d’organisations. Elle n’explique pas, dans les passages publiés, l’origine de cet usage, la cause initiale de l’activité CI ou un éventuel lien entre les deux chemins.

Surtout, « aucune preuve d’accès aux données par une compromission de la plateforme » ne veut pas dire « aucune donnée accédée » ni « aucun client affecté ». C’est une conclusion limitée à un mécanisme précis, pas une absence générale de risque.

## Une reprise contrôlée

Lors de la restauration du 15 décembre, HashiCorp désactive `auto-apply` sur tous les runs et workspaces. Le bulletin demande aux clients de se connecter et de réactiver « auto approve » lorsqu’ils le souhaitent. La documentation nomme ce réglage principal `auto-apply` : il concerne les runs créés par l’interface, l’API et les webhooks de gestion de versions. Un réglage distinct existe pour les run triggers ; les runs lancés en CLI utilisent l’option `-auto-approve`, et certaines exécutions nécessitent une approbation humaine.

Cette reprise contrôlée laisse aux clients le choix du moment où remettre leurs automatisations en route. HashiCorp indique également avoir renouvelé l’ensemble des identifiants d’accès cloud, des identifiants de services internes et de contrôle de source, ainsi que des clés cryptographiques internes. L’entreprise a reconstruit ses infrastructures d’hébergement et de déploiement, renforcé la segmentation et les politiques d’accès, retiré les bots de son organisation GitHub et augmenté sa surveillance.

Pour les offres Standard et Premium, la rétention des journaux d’audit est étendue pour inclure les enregistrements remontant au **26 novembre 2026**. Cette extension prend fin le **28 décembre**, avant un retour à la rétention normale de 14 jours. Les journaux sont accessibles via l’API Audit trails.

## Ce qu’il faut faire

- **Si HashiCorp vous a notifié**, mènez l’investigation demandée sur l’usage de vos jetons d’API et consultez les journaux d’activité, y compris les indicateurs de compromission publiés le 7 décembre.
- **Si vous êtes en offre Standard ou Premium**, exportez les journaux utiles via l’API Audit trails avant la fin de la rétention étendue annoncée pour le 28 décembre.
- **Avant de réactiver `auto-apply`**, vérifiez les runs, les workspaces et les artefacts que vous vous apprêtez à remettre en automatisation. HashiCorp laisse ce réarmement à la discrétion de chaque client.
- **Pour les dépendances Terraform**, le 8 décembre maintenait les recommandations du 7 : utiliser les fichiers de verrouillage et les canaux de distribution officiels. Le bulletin du 17 décembre ne précise pas explicitement la levée de toutes les précautions temporaires : consultez sa version à jour avant de modifier vos pratiques.

L’épisode montre qu’une suspension préventive peut être décidée avant que le lien entre deux activités soit établi. La question ouverte est maintenant l’origine des jetons utilisés et l’existence éventuelle d’un lien entre les deux chemins. En attendant, la bonne réaction consiste à vérifier ses propres journaux plutôt qu’à conclure trop vite à une compromission générale — ou à écarter tout risque pour les clients.

## Sources

- [Bulletin HashiCorp HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844), publié le 7 décembre 2026 et mis à jour le 17 décembre à 20 h 22 UTC.
- [Page de statut de l’incident HCP Terraform](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W), restauration complète le 15 décembre 2026 à 5 h 33 UTC.
- [Documentation HCP Terraform : paramètres des workspaces](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/settings), fonctionnement d’`auto-apply`, des run triggers et de `-auto-approve`.
