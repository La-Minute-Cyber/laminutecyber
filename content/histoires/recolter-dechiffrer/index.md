---
title: "« Récolter maintenant, déchiffrer plus tard » : le guide de migration post-quantique"
coverTitle: "Migration post-quantique"
coverKicker: "Guide · décembre 2026"
date: 2026-12-22
format: "dossier"
featured: true
featuredOrder: 3
showHero: False
tags: ["NSA", "Cryptographie post-quantique", "Chiffrement", "NIST", "ANSSI", "Crypto-agilité", "IA"]
summary: "La NSA et le NIST alertent sur des données chiffrées collectées aujourd’hui pour être déchiffrées plus tard. Standards, hybridation et crypto-agilité : comment prioriser une migration post-quantique sans prédire la date de la menace."
authors:
    - "gabin"
---

La NSA affirme que des adversaires collectent déjà des informations chiffrées pour les déchiffrer lorsque les capacités nécessaires seront disponibles. Le NIST appelle ce scénario *harvest now, decrypt later*, que nous traduisons par « récolter maintenant, déchiffrer plus tard ». Il ne fixe aucune date de bascule : le NIST recommande de commencer parce que les transitions précédentes ont souvent pris 10 à 20 ans et que certaines données doivent rester secrètes bien plus longtemps. Ce dossier distingue la menace quantique, les annonces sur la super intelligence (SI) et les chantiers concrets de migration.

## Une menace de confidentialité, pas une date de bascule

L’ordre exécutif américain EO 14412 décrit le risque dès juin 2026 : enregistrer des informations maintenant pour les déchiffrer lorsque des ordinateurs quantiques à grande échelle seront opérationnels. Concrètement, un adversaire conserve des flux chiffrés — VPN, échanges web, archives — sans pouvoir les lire. Si l’algorithme utilisé cède un jour, ces archives peuvent être exposées rétroactivement.

![Les quatre étapes de la collecte et du déchiffrement rétroactif](mecanisme.png)

Plus une donnée doit rester confidentielle longtemps, plus ce scénario compte. Le rapport NISTIR 8547 apporte une nuance importante : les signatures ne sont pas concernées par cette collecte rétroactive. L’authentification reste sûre tant que ses algorithmes sont sûrs au moment où elle est utilisée ; sa migration suit donc un autre calendrier. De même, la fiche ANSSI sur TLS distingue le handshake asymétrique, concerné, de la partie Record symétrique, qui n’est pas directement impactée. Le post-quantique ne signifie pas que « tout le chiffrement est cassé ».

## Ce que les annonces sur la super intelligence changent — et ne changent pas

Le 2 décembre, l’ONCD, la NSA et la CISA ont indiqué que des modèles de « super intelligence » (SI) dits « frontier » avaient démontré leur capacité à résoudre certains des problèmes mathématiques les plus complexes, jusqu’alors non résolus, et que des entreprises avaient divulgué des découvertes affectant certains systèmes cryptographiques. Leur évaluation explicite : ces avancées ne représentent **pas une menace immédiate et généralisée** pour cette cryptographie.

Le texte ne détaille pas la nature de ces découvertes. Il serait donc incorrect d’en déduire que ces modèles ont cassé des algorithmes déployés, encore moins qu’ils équivaudraient à un ordinateur quantique. Le communiqué de la NSA parle de menace significative, mais la déclaration conjointe apporte la limite essentielle. Ce dossier retient cette formulation précise, sans spéculation.

![Extrait du communiqué de la NSA du 2 décembre 2026](alerte-nsa.png)
*Extrait du [communiqué de la NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) du 2 décembre 2026, à lire avec la [déclaration conjointe ONCD/NSA/CISA](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf).*

## Les standards existent, l’hybridation organise la transition

Le NIST a finalisé trois standards en août 2024 : FIPS 203 (ML-KEM) pour l’établissement de clés, FIPS 204 (ML-DSA) pour les signatures et FIPS 205 (SLH-DSA), une signature de secours fondée sur une autre approche mathématique. Ils sont utilisables maintenant ; il ne faut pas attendre de futurs standards pour commencer.

En mars 2026, l’ANSSI recommande de viser la sécurité post-quantique pour un mécanisme utilisé au-delà du 1er janvier 2030 ou exposé à une attaque rétroactive. Elle précise qu’il s’agit d’une estimation très approximative, à sa date de rédaction, du temps minimal nécessaire à la maturation des technologies de calcul quantique, révisable selon les progrès.

Son référentiel privilégie l’hybridation : combiner un mécanisme classique éprouvé et un mécanisme post-quantique pour éviter une régression de sécurité. Dans les cas généraux présentés, ML-KEM et ML-DSA doivent être hybridés pour satisfaire ses règles classiques et post-quantiques. SLH-DSA, qui repose sur une fonction de hachage, est distingué et peut être utilisé sans hybridation dans ce référentiel.

Le NIST ajoute une contrepartie : les solutions hybrides ajoutent de la complexité, des coûts et des risques d’implémentation. Elles sont généralement conçues comme des étapes temporaires vers des outils uniquement post-quantiques, pas comme une fin en soi.

## Un plan de migration en cinq chantiers

Le guide NIST CSWP 39-upd1 propose un cycle continu plutôt qu’un simple remplacement d’algorithme.

![Les cinq chantiers d’une migration post-quantique](migration.png)

1. **Gouverner** : nommer un responsable, définir une politique cryptographique et associer métiers, sécurité, achats et fournisseurs.
2. **Inventorier** : recenser applications, bibliothèques, protocoles, matériels, firmwares, algorithmes, clés et flux de données, y compris chez les prestataires, et repérer les lacunes des outils de suivi.
3. **Prioriser** : croiser criticité et durée de confidentialité. Commencer par l’établissement de clés pour les données sensibles à long terme, puis traiter les migrations les plus complexes — PKI, signatures et firmwares.
4. **Déployer prudemment** : piloter sur un périmètre comme TLS ou un VPN, tester l’interopérabilité, les performances et la taille des messages, puis hybrider lorsque c’est recommandé.
5. **Répéter** : mesurer les progrès, remplacer les algorithmes sans interrompre les services et recommencer l’inventaire à chaque évolution. C’est la crypto-agilité.

Dans sa fiche de février 2026, l’ANSSI citait déjà DH + ML-KEM dans OpenSSL 3.5.0 et des intégrations hybrides dans Chrome sur poste de travail et Meta Fizz. Elle constatait en revanche que l’hybridation des certificats et des signatures dans TLS 1.3 n’avait pas encore de standard officiel. Ces constats sont datés : ils ne décrivent pas nécessairement l’état du protocole en décembre.

## Les dates ont un périmètre

Les échéances du NIST concernent d’abord les systèmes fédéraux américains. L’EO 14412 impose aux systèmes à haute valeur ou à impact élevé l’établissement de clés post-quantique au 31 décembre 2030 et les signatures au 31 décembre 2031. Le NISTIR 8547 conserve un objectif fédéral général de migration en 2035, avec dépréciation des algorithmes vulnérables après 2030 et interdiction après 2035 dans ses standards.

Ces dates ne sont pas des obligations pour une entreprise française. La recommandation ANSSI de viser le post-quantique au-delà de 2030 est elle aussi une estimation, pas l’annonce de l’arrivée d’un ordinateur quantique. La bonne question n’est donc pas seulement « quand la menace arrivera-t-elle ? », mais « combien de temps mes données doivent-elles rester secrètes, et combien de temps me faudra-t-il pour migrer ? ».

## Ce qu’il faut faire

- **Choisir un périmètre pilote** : un flux TLS ou VPN, des archives à longue confidentialité ou un firmware difficile à mettre à jour.
- **Interroger les fournisseurs** : algorithmes utilisés, support post-quantique, modes hybrides, crypto-agilité et plan de migration.
- **Tester avant de généraliser** : interopérabilité, performances, taille des messages et retour arrière, en laboratoire puis sur un périmètre limité.
- **Inscrire la crypto-agilité dans les achats** et prévoir le remplacement ou le retrait des systèmes incapables d’évoluer.

Le premier livrable n’est pas un nouvel algorithme : c’est une carte des dépendances cryptographiques et des données à protéger durablement. Sans elle, difficile de prioriser autrement que dans l’urgence.

*Mise à jour du 22/12 : article étendu en dossier avec les guides NISTIR 8547, NIST CSWP 39-upd1 et les référentiels ANSSI 2026.*

## Sources

- [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/), 22 juin 2026, menace de collecte rétroactive et échéances fédérales américaines.
- [Déclaration conjointe ONCD/NSA/CISA](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf), 2 décembre 2026, avancées des modèles de super intelligence (SI) et absence de menace immédiate et généralisée selon leur évaluation.
- [Communiqué de la NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), 2 décembre 2026, extrait conservé dans l’article.
- [NIST : premiers standards post-quantiques finalisés](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards), 13 août 2024, FIPS 203, 204 et 205.
- [NISTIR 8547 : Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final), octobre 2026, priorisation, hybridation et calendriers.
- [NIST CSWP 39-upd1 : Considerations for Achieving Crypto Agility](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final), décembre 2025, incluant les mises à jour du 29 juin 2026.
- [ANSSI-PG-083 : choix et dimensionnement des mécanismes cryptographiques](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf), 20 mars 2026.
- [ANSSI-FT-115 : Transition post-quantique de TLS 1.3](https://messervices.cyber.gouv.fr/documents-guides/transition_post_quantique_tls_1_3.pdf), version 1.0 du 2 février 2026.
