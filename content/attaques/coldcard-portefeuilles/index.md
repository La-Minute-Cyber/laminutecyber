---
title: "COLDCARD : plus de 100 M$ volés sur des portefeuilles matériels"
coverTitle: "100 M$ volés"
coverKicker: "Coinkite · 30 juillet 2026"
date: 2026-08-05
showHero: False
tags: ["COLDCARD", "Coinkite", "Bitcoin", "Portefeuille matériel", "Cryptomonnaies"]
summary: "Le 30 juillet 2026, Coinkite révèle qu'un bug de firmware vieux de cinq ans a affaibli la génération des graines de ses portefeuilles COLDCARD. Des attaquants ont régénéré les clés hors ligne et volé plus de 100 M$ en bitcoins, selon des estimations publiées le 5 août."
authors:
    - "gabin"
---

Le 30 juillet 2026, le fabricant canadien Coinkite révèle une faille dans ses portefeuilles matériels COLDCARD : un bug de firmware vieux de cinq ans a affaibli la génération des graines (seeds) qui dérivent les clés privées. Les appareils n'ont pas été piratés à distance : des attaquants ont régénéré hors ligne les clés des graines faibles et vidé les portefeuilles. Le 5 août, les estimations font état de plus de 100 M$ en bitcoins volés sur près de 5 000 portefeuilles selon Radio-Canada (plus de 5 200 adresses selon TRM Labs).

![Chronologie de l'incident COLDCARD, de mars 2021 au 5 août 2026](chronologie.png)

## Une graine affaiblie depuis mars 2021

En mars 2021 (firmware 4.0.1), une erreur d'intégration à la compilation a fait utiliser le générateur logiciel de MicroPython au lieu du générateur matériel, explique Coinkite. Les clés sont passées de 128 bits visés à environ 72 bits sur les Mk4, Q et Mk5 (Coinkite), voire 40 bits sur les plus anciens (TRM Labs) : assez faibles pour être devinées par force brute, sans toucher à l'appareil. L'avis initial, limité au Mk3, a été étendu à tous les modèles le 1er août.

![Extrait de l'avis de sécurité de Coinkite, mis à jour le 1er août 2026](avis-coinkite.png)
*L'[avis de Coinkite](https://blog.coinkite.com/coldcard-mk3-seed-generation-warning/) du 30 juillet 2026, mis à jour le 1er août — capture d'une [archive Wayback du 3 août 2026](https://web.archive.org/web/20260803004616/https://blog.coinkite.com/coldcard-mk3-seed-generation-warning/), la page live ayant été modifiée depuis.*

## Ce qu'il faut faire

Mettre à jour le firmware ne répare pas une graine déjà générée. Coinkite demande d'en générer une nouvelle sur un firmware corrigé (4.2.0 pour les Mk2/Mk3, 5.6.0 ou 1.5.0Q selon le modèle, 6.6.0X ou 6.6.0QX en branche Edge) et d'y migrer les fonds, avec un test d'abord. Échappent à ce risque les graines créées avec au moins 50 lancers de dés indépendants et privés ; une phrase secrète BIP-39 forte et unique ajoute une barrière, sans dispenser de migrer. TAPSIGNER, OPENDIME et SATSCARD ne sont pas concernés.

## Un montant qui reste à préciser

Le 5 août, TRM Labs chiffrait le butin à environ 1 816 BTC (près de 116 M$) sur plus de 5 200 adresses, en au moins quatre vagues, citant le décompte de Galaxy Research. Radio-Canada parlait de plus de 100 M$ US et de près de 5 000 portefeuilles sur la même base ; Coinkite dit ne pas connaître le montant. Aucune attribution n'est établie, TRM Labs évoquant plusieurs attaquants possibles. Coinkite a détruit son stock vulnérable et affirme coordonner avec les forces de l'ordre. Les chiffres restent préliminaires.

## Sources

- [Avis de sécurité de Coinkite, 30 juillet 2026, mis à jour le 1er août](https://blog.coinkite.com/coldcard-mk3-seed-generation-warning/)
- [Coinkite : analyse technique de la faille d'entropie, 30 juillet 2026](https://blog.coinkite.com/entropy-technical-backgrounder/)
- [Coinkite : « Update, Sunday. », 2 août 2026](https://blog.coinkite.com/update-sunday/)
- [TRM Labs : Inside the USD 116 Million Coldcard Hack, 5 août 2026](https://www.trmlabs.com/resources/blog/the-largest-hardware-wallet-exploit-of-2026-inside-the-usd-116-million-coldcard-hack)
- [Radio-Canada : Coldcard, un bogue informatique coûte 100 M$ US, 5 août 2026](https://ici.radio-canada.ca/nouvelle/2273388/coinkite-coldcard-vol-bitcoins-crypto)
