---
title: "Opération REACTIV : l'ANSSI recense 99 fuites de données dans les services de l'État"
coverTitle: "Opération REACTIV"
coverKicker: "ANSSI · 30 septembre 2026"
date: 2026-09-30
showHero: False
tags: ["ANSSI", "CERT-FR", "Fuite de données", "Administration", "Metabase"]
summary: "Lancée le 1er septembre 2026 à la demande du Premier ministre, l'opération REACTIV permet à l'ANSSI d'imposer des mesures d'urgence aux ministères. Le premier point de situation du CERT-FR, publié le 30 septembre, recense 99 violations de données signalées depuis le 1er août."
authors:
    - "gabin"
---

Le 1er septembre 2026, le Premier ministre a demandé à l'ANSSI une capacité renforcée de réaction face aux fuites de données touchant les services de l'État. Baptisée REACTIV (« REponse & ACTion Interministérielle face aux Violations de données »), l'opération a été annoncée le 7 septembre. Son premier point de situation, publié par le CERT-FR le 30 septembre, recense 99 violations de données portées à la connaissance de l'Agence depuis le 1er août, dont 67 confirmées et 32 en cours de traitement selon le décompte du CERT-FR.

## L'ANSSI peut imposer des mesures d'urgence

Jusqu'ici, l'ANSSI accompagnait les ministères. Avec REACTIV, elle peut leur faire prendre, dans des délais contraints, les mesures d'urgence qui s'imposent pour protéger les données des citoyens confiées aux administrations. Elle centralise aussi la communication technique de crise en cas d'attaque touchant des services de l'État. L'opération complète la feuille de route de sécurité numérique de l'État 2026-2027, dont la mise en œuvre doit être accélérée.

![Passage du point de situation du CERT-FR sur l'autorité renforcée de l'ANSSI](cert-fr-reactiv.png)
*Le [point de situation du CERT-FR](https://cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-006/), publié le 30 septembre 2026.*

## Un été de fuites dans de nombreux ministères

Le rapport détaille des incidents dans plusieurs ministères : à la DGFiP, les données fiscales d'environ 353 000 particuliers et 252 000 professionnels, et des données cadastrales concernant 434 000 propriétaires ; à l'Éducation nationale, l'exfiltration potentielle des données de 4,35 millions d'enseignants (application GAIA) et, selon une revendication publique du 17 août, l'exfiltration d'un million d'élèves de l'académie de Créteil (SIECLE). Le 7 septembre, une fuite revendiquée sur un portail du Service national universel exposerait 275 000 utilisateurs ; les investigations sont en cours.

![Personnes concernées par les principales fuites de l'été 2026](fuites.png)

## Des vulnérabilités qui reviennent d'un incident à l'autre

Comptes compromis par des infostealers, absence d'authentification multifacteur ou second facteur faible, failles de contrôle d'accès (IDOR) : les vecteurs se répètent. La faille CVE-2026-72898 de Metabase (injection SQL, correctif disponible depuis le 6 août, exploitation massive observée depuis début août) a compromis neuf instances au sein de ministères. Relevant des services du Premier ministre, le laboratoire d'innovation de l'ANSSI et deux instances de la DINUM ont également été compromis, ces dernières contenant des données déjà publiques.

Le CERT-FR prévient que ces chiffres sont susceptibles d'évoluer : les investigations se poursuivent.

## Sources

- [Point de situation de l'opération REACTIV – septembre 2026, CERT-FR (CERTFR-2026-CTI-006), 30 septembre 2026](https://cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-006/)
- [Communiqué de l'ANSSI, 7 septembre 2026](https://cyber.gouv.fr/actualites/cyberattaques-lanssi-met-en-place-une-capacite-renforcee-de-reaction-dediee-aux-services-de-letat/)
- [Avis CERT-FR CERTFR-2026-AVI-1075 sur les vulnérabilités de Metabase, 24 août 2026](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1075)
- [IT-Connect : REACTIV, l'ANSSI peut imposer des mesures aux ministères, 9 septembre 2026](https://www.it-connect.fr/anssi-reactiv-violations-donnees-services-etat/)
