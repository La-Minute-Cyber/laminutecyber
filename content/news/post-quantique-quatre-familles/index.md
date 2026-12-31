---
title: "Post-quantique : cinq agences américaines nomment les algorithmes à remplacer d'abord, dont P-256 et Ed25519"
coverTitle: "Algorithmes à migrer"
coverKicker: "Post-quantique · 30 décembre 2026"
date: 2026-12-30
format: "article"
showHero: False
tags: ["Cryptographie post-quantique", "NSA", "CISA", "NIST", "ANSSI", "Courbes elliptiques", "IA"]
summary: "La NSA, la CISA, le NIST, le directeur du renseignement national et le directeur national de la cyber désignent quatre familles d'algorithmes à migrer en priorité après les découvertes mathématiques des IA : DSA, groupes Diffie-Hellman dépréciés, cryptographie à couplages et courbes elliptiques autres que P-384 et P-521."
authors:
  - "gabin"
---

Quatre semaines après leur première alerte, cinq autorités américaines ont précisé le 30 décembre quels algorithmes migrer d'abord vers la cryptographie post-quantique. La [déclaration conjointe](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography) de la NSA, de la CISA, du NIST, du directeur du renseignement national (ODNI) et du directeur national de la cyber (ONCD) nomme quatre familles. La dernière concerne des courbes elliptiques omniprésentes : P-256, qui protège une grande partie des connexions HTTPS, et Ed25519, très utilisée pour les clés SSH et la signature de code.

## Quatre familles, trois à traiter tout de suite

Le texte reprend le constat du 2 décembre : des découvertes mathématiques de laboratoires d'IA américains « présentent un risque » pour une partie de la cryptographie à clé publique. Il classe DSA, les groupes Diffie-Hellman dépréciés et la cryptographie à couplages parmi les plus vulnérables, à corriger « immédiatement », par une mise à jour ou des mesures compensatoires. Les courbes sur corps premier, hors P-384 et P-521, doivent faire l'objet d'une transition « rapide », sans date fixée.

![Les quatre familles d'algorithmes désignées le 30 décembre et leur niveau de priorité](priorites.png)

Selon The Record, les responsables américains ont précisé que la situation ne s'aggravait pas depuis le 2 décembre, sans dire si des adversaires avaient reproduit ces découvertes. La CISA et le NIST doivent publier d'autres conseils dans les prochains jours.

![Liste des quatre familles d'algorithmes dans la déclaration publiée par la CISA](declaration-cisa.png)
*La [déclaration conjointe du 30 décembre](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography), publiée par la CISA.*

## Ce qu'il faut faire

L'ANSSI allait déjà dans ce sens : dans un [avis du 18 décembre](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/), elle recommande des courbes elliptiques d'au moins 384 bits et RSA d'au moins 3 072 bits, et demande un inventaire « le plus exhaustif possible » des usages cryptographiques. Commencez par les services exposés sur Internet, les données qui doivent rester secrètes longtemps et les clés des infrastructures de confiance, comme le demande aussi le texte américain. Cherchez les VPN qui négocient encore les groupes IKE 22 à 24, les clés SSH en Ed25519 et les certificats en P-256, et visez l'hybridation avec les algorithmes post-quantiques standardisés. Notre dossier [« Récolter maintenant, déchiffrer plus tard »](/histoires/recolter-dechiffrer/) détaille la méthode.

## Sources

- [Déclaration conjointe ODNI, ONCD, NSA, CISA et NIST, 30 décembre 2026](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography)
- [Avis de l'ANSSI sur les courbes elliptiques et la transition post-quantique, 18 décembre 2026](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/)
- [NIST, publication de FIPS 186-5 (DSA conservé pour la seule vérification), février 2023](https://csrc.nist.gov/news/2023/nist-releases-fips-186-5-and-sp-800-186)
- [Intelligence and security agencies specify four cryptologic algorithms, The Record, 30 décembre 2026](https://therecord.media/nsa-cisa-dni-nist-specify-four-cryptologic-algorithms-for-upgrades)
- [US agencies name the cryptographic algorithms most at risk, SiliconANGLE, 30 décembre 2026](https://siliconangle.com/2026/12/30/us-agencies-name-the-cryptographic-algorithms-most-at-risk-from-ai-lab-discoveries/)
