---
title: "Amendes.gouv.fr : le paiement en ligne suspendu après la diffusion revendiquée de 2,7 millions d'amendes"
coverTitle: "Amendes.gouv.fr suspendu"
coverKicker: "24 décembre 2026"
date: 2026-12-24
une: 2026-12-25
showHero: False
tags: ["ANTAI", "Amendes", "Fuite de données", "Ministère de l'Intérieur", "Hameçonnage"]
summary: "Le ministère de l'Intérieur a suspendu le télépaiement des contraventions après qu'un pirate a diffusé des fichiers attribués à amendes.gouv.fr. L'État affirme qu'aucune donnée personnelle n'est concernée, mais les fichiers contiendraient des numéros de carte partiels."
authors:
    - "gabin"
---

Le 24 décembre, le ministère de l'Intérieur a suspendu « à titre conservatoire » le paiement en ligne des contraventions sur amendes.gouv.fr. Quelques heures plus tôt, un pirate se présentant comme Angel_Batista avait diffusé sur un forum une archive de 6,3 Go qu'il dit avoir extraite du site. Le ministère annonce une plainte et des « investigations techniques ». Le site est resté en maintenance jusqu'au 30 décembre au matin.

![Page d'accueil d'amendes.gouv.fr : « Le site est actuellement en cours de maintenance »](maintenance.png)
*La [page d'accueil d'amendes.gouv.fr](https://www.amendes.gouv.fr/), le 25 décembre 2026.*

## Plus de 21 ans d'amendes

Selon l'analyse du site spécialisé FrenchBreaches, l'archive compte 2 731 067 numéros d'amende distincts, pour des infractions datées de mars 2005 à décembre 2026. Plus d'un million de dossiers portent un numéro de carte bancaire partiellement masqué, avec son type et sa date d'expiration, ainsi que des références de transaction. Aucun numéro de carte complet n'a été trouvé, et le nombre de personnes concernées est inconnu. Le pirate affirme aussi avoir eu accès à bien plus de données : rien ne l'étaye.

![Graphique en barres : 2,73 millions de numéros d'amende, dont 1,13 million de dossiers avec un numéro de carte partiel, selon FrenchBreaches](contenu-fichiers.png)

## Ce que dit l'État

Le ministère affirme qu'« aucune donnée personnelle n'est concernée » et que les éléments disponibles ne permettent pas d'établir que les données proviennent d'un accès non autorisé à son système d'information. Selon lui, elles sont hébergées chez le prestataire de télépaiement de l'ANTAI, qu'il ne nomme pas. Il ne dit pas si ce prestataire a été piraté.

Selon Radio France, le parquet de Paris a ouvert une enquête. D'après Le Monde, cité par FrenchWeb, elle est confiée à la brigade de lutte contre la cybercriminalité et l'ANSSI a confirmé la compromission. Aucune communication officielle ne le confirme à ce stade.

## Ce qu'il faut faire

Pendant la coupure, le ministère indiquait qu'on pouvait payer par chèque, par serveur vocal, chez un buraliste ou sur les terminaux de la Française des Jeux. Si les fichiers sont authentiques, de vraies références d'amende pourraient rendre de faux avis de paiement très crédibles : ne payez pas depuis un lien reçu par SMS ou e-mail, et tapez vous-même l'adresse du site officiel. Si vous avez déjà réglé une amende par carte, un coup d'œil à vos relevés ne coûte rien.

*Mise à jour du 30/12 : le paiement en ligne a repris le 30 décembre au matin. Selon Radio France, le ministère de l'Intérieur accorde un délai supplémentaire de 12 jours à ceux dont la date limite de paiement tombait pendant la coupure.*

*Mise à jour du 01/01 : amendes.gouv.fr affiche de nouveau une page de maintenance le 1er janvier 2027. La veille, selon l'AFP, Laurent Nuñez avait annoncé la fermeture pour trois jours du site de [France Titres](/attaques/france-titres-sites-etat-coupes/), piraté, un blocage qui devait aussi concerner celui de l'ANTAI.*

## Sources

- [Page d'accueil d'amendes.gouv.fr (en maintenance du 24 au 30 décembre, puis de nouveau le 1er janvier 2027)](https://www.amendes.gouv.fr/)
- [Radio France (ICI) : déclarations du ministère de l'Intérieur et moyens de paiement](https://www.ici.fr/infos/faits-divers-justice/suspicion-de-cyberattaque-du-systeme-de-traitement-des-contraventions-l-acces-au-site-suspendu-5305568)
- [Radio France (ICI) : le site de télépaiement de nouveau accessible, 30 décembre 2026](https://www.ici.fr/infos/faits-divers-justice/amendes-le-site-de-telepaiement-des-contraventions-de-nouveau-accessible-3293780)
- [France 3 Bretagne : « aucune donnée personnelle n'est concernée », selon le ministère](https://france3-regions.franceinfo.fr/bretagne/ille-et-vilaine/rennes/piratage-du-site-de-paiement-des-contraventions-le-ministere-de-l-interieur-affirme-qu-aucun-donnee-personnelle-n-est-concernee-3471410.html)
- [LCP (avec AFP) : fermeture des sites de France Titres et de l'ANTAI, 31 décembre 2026](https://lcp.fr/actualites/cyberattaques-les-enqueteurs-sur-la-piste-d-un-auteur-commun-deux-sites-publics)
- [FrenchBreaches : analyse des fichiers diffusés](https://frenchbreaches.com/alertes/amendes-gouv-fr-antai-piratage-fuite-donnees-contraventions-my1nmgwwq8p34lcet4)
- [FrenchWeb : enquête du parquet de Paris et avis de l'ANSSI, selon Le Monde](https://www.frenchweb.fr/breaking-news/amendes-gouv-fr-a-l-arret-quatorze-jours-apres-l-alerte-publique-de-la-cnil-sur-la-cybersecurite-de-bercy/c8bd8a1b-391d-4791-8ee8-d885bfcbf17b)
- [ZATAZ : la revendication d'Angel_Batista](https://www.zataz.com/amendes-gouv-fr-27-millions-damendes-dans-la-nature/)
- [Le Monde Informatique : la fuite revendiquée](https://www.lemondeinformatique.fr/cybersecurite-conformite/amendes-gouv-fr-un-pirate-revendique-la-fuite-de-2-7-millions-d-amendes-et-de-donnees-bancaires)
