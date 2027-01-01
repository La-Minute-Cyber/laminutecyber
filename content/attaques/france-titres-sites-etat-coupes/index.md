---
title: "France Titres : des données compromises, l'État ferme impots.gouv.fr et les sites de l'Intérieur par précaution"
coverTitle: "L'État coupe ses sites"
coverKicker: "France Titres · 31 décembre 2026"
date: 2026-12-31
format: "dossier"
une: 2027-01-01
showHero: False
tags: ["France Titres", "ANTS", "DGFiP", "Ministère de l'Intérieur", "Fuite de données", "0xRuby", "Parcoursup"]
summary: "Le ministère de l'Intérieur confirme une compromission de données chez France Titres et coupe ses sites ouverts au public ; la DGFiP ferme impots.gouv.fr jusqu'au 4 janvier. Le parquet relie quatre attaques à un même auteur."
authors:
  - "gabin"
---

Le 31 décembre, le ministère de l'Intérieur a confirmé une « compromission de données », caractérisée en fin de matinée, chez France Titres, l'ex-ANTS, qui délivre permis de conduire, cartes d'identité et passeports. Les demandes de permis étaient suspendues depuis la veille au soir ; tout le site est désormais fermé. Le même jour, la DGFiP a coupé par précaution impots.gouv.fr et toutes ses applications en ligne jusqu'au matin du 4 janvier, et le parquet de Paris a relié à un même auteur quatre attaques contre des sites publics en une semaine. Ce dossier distingue ce qui est confirmé de ce qui n'est que revendiqué, et dit ce que ces coupures changent pour les usagers.

## Chez France Titres, une intrusion puis une compromission confirmée

Selon le [communiqué du ministère](https://www.interieur.gouv.fr/actualites/communiques-de-presse/france-titres-suspension-temporaire-du-site-des-services-en-ligne-a-suite-dun-incident-de-securite), France Titres a eu connaissance de l'incident le mercredi 30 décembre. Jeudi matin, Laurent Nuñez parlait sur BFMTV d'une intrusion, en assurant qu'il n'y avait « pas eu exfiltration de données », selon franceinfo. Quelques heures plus tard, le ministère écrivait qu'une compromission avait été « caractérisée en fin de matinée » et que des données personnelles issues des services en ligne « semblent » touchées, des vérifications étant en cours.

À titre conservatoire, l'ensemble des services en ligne de France Titres est coupé le temps des opérations de sécurisation. L'ANSSI a été alertée, et France Titres doit signaler les faits à la procureure de Paris au titre de l'article 40 du code de procédure pénale. Si la compromission est confirmée, France Titres notifiera la CNIL et informera les usagers concernés. C'est la deuxième fois cette année : en avril, une [intrusion sur le même portail](/attaques/ants-france-titres-idor/) avait touché 11,7 millions de comptes selon le ministère.

## L'État coupe lui-même ses services

Le 31 décembre, Laurent Nuñez a annoncé en point presse la fermeture de tous les sites du ministère de l'Intérieur ouverts au public pendant trois jours, « pour effectuer les vérifications nécessaires », selon franceinfo. D'après l'AFP, le site de l'ANTAI, qui sert à payer les amendes, était aussi concerné ; amendes.gouv.fr était en maintenance le 1er janvier à la mi-journée.

La DGFiP est allée plus loin. Sans faire état d'une intrusion chez elle, elle a suspendu « par précaution » l'accès à toutes ses applications exposées sur Internet, y compris celles de ses partenaires, « dans un contexte de recrudescence des cyberattaques visant les sites publics comme privés ». Jusqu'au matin du 4 janvier, impossible d'ouvrir son espace particulier ou professionnel, ni même de télécharger un formulaire. Des « mesures de tolérance » sont promises pour les démarches et les paiements bloqués.

![Extrait de la page affichée sur impots.gouv.fr pendant la fermeture](avis-impots-gouv.png)
*L'[avis de fermeture d'impots.gouv.fr](https://www.impots.gouv.fr/), affiché sur tout le site à partir du 31 décembre 2026.*

Le Premier ministre avait préparé le terrain la veille. Sur X, Sébastien Lecornu a décrit « une vague de cyberattaques d'une ampleur et d'une intensité sans précédent », en mettant en cause l'intelligence artificielle, qui « permet désormais une industrialisation des attaques ». Il a prévenu que des services seraient suspendus dès qu'une attaque est détectée, le temps de corriger les failles. La sécurisation de l'existant « doit désormais primer » sur les nouveaux usages numériques, a-t-il ajouté.

## Une semaine, quatre cibles, un même auteur

![Chronologie des attaques et des fermetures de sites publics, du 21 décembre 2026 au 4 janvier 2027](chronologie.png)

La série commence avant Noël. Dans la nuit du 23 au 24 décembre, un intrus vole des données sur [cadastre.gouv.fr](/attaques/cadastre-gouv-fr-vol-donnees/) : comptes utilisateurs et documentation cadastrale, propriétaires compris, selon Bercy. Dans la nuit du 29 au 30, le site de l'Assemblée nationale et celui des élections législatives sont défigurés : la page d'accueil est remplacée par un écran noir signé. Le 31, le ministère de l'Enseignement supérieur confirme une attaque contre parcoursup.gouv.fr, le site d'information, distinct de la plateforme où les candidats formuleront leurs vœux à partir du 18 janvier.

Jeudi soir, le parquet de Paris a réuni ces quatre affaires (cadastre, Assemblée, France Titres, Parcoursup) dans une même enquête confiée à l'Office anti-cybercriminalité (OFAC). Les enquêteurs ont « confirmé » qu'elles avaient été « commises par le même acteur malveillant », selon le parquet cité par l'AFP. Sur un forum, un pirate signant « 0xRuby » avait revendiqué au moins les attaques du cadastre et de l'Assemblée.

## Ce qui est établi, ce qui est revendiqué

Les autorités ont confirmé des vols ou compromissions de données au cadastre, chez France Titres et sur le site d'information de Parcoursup. Pour ce dernier, le ministère affirme qu'« aucune donnée personnelle de candidat n'est concernée », mais reconnaît que les noms, prénoms et adresses électroniques professionnelles de personnels et de prestataires ont fuité. À l'Assemblée, seul le défaçage est confirmé, ce qui ne prouve pas que ses bases internes aient été atteintes.

Tout le reste vient du pirate et n'a pas été vérifié. Pour France Titres, il revendique 120 millions d'enregistrements, dont près de 5 millions de demandes de permis et 70 000 copies de cartes d'identité et de passeports, selon franceinfo et le blog FrenchBreaches. Il avançait déjà 81 millions d'enregistrements pour le cadastre et plus de 35 millions pour l'Assemblée. Pour Parcoursup, l'analyse du fichier publié par IT-Connect relève 2 millions de lignes : le contenu du site, des questionnaires anonymes et 66 comptes d'administration, mais aucun dossier de candidat.

Restent inconnus : la nature exacte des données prises chez France Titres et le nombre de personnes concernées, la porte d'entrée utilisée sur chaque site, et le rôle réel de l'IA dans ces attaques précises. Le 21 décembre, le C4, qui réunit l'ANSSI, le COMCYBER et les services de renseignement, avait [alerté sur les intrusions automatisées par IA](/news/cert-fr-ia-agentique-offensive/) ; rien ne relie publiquement cette série à de tels outils.

## Un contexte qui dépasse la France

Ces fermetures tombent huit jours après la promulgation de la [loi de transposition de NIS2](/news/loi-resilience-nis2-adoptee/), dont Sébastien Lecornu veut les décrets « en quelques semaines ». Le 24 décembre, l'Intérieur avait déjà coupé [Hesperis](/attaques/ministere-interieur-hesperis/), l'accès mobile à ses messageries, dans une affaire distincte confiée à la DGSI. Et selon The Record, des banques de plusieurs pays européens ont elles aussi restreint leurs services en ligne pendant les fêtes.

## Ce qu'il faut faire

- **Pour vos impôts**, rien ne presse : réouverture prévue le 4 janvier au matin, avec des mesures de tolérance.
- **Pour un permis, une carte d'identité ou un passeport**, attendez la réouverture du site officiel ants.gouv.fr. Ne passez pas par un site qui propose de « débloquer » votre démarche.
- **Méfiez-vous des SMS, appels et courriels** se réclamant de France Titres, des impôts ou de l'ANTAI dans les semaines qui viennent : le ministère met lui-même en garde. Si des pièces d'identité ont bien été copiées, elles peuvent servir à des usurpations ; aucune administration ne vous demandera vos codes ou vos coordonnées bancaires par message.
- **Par prudence, si vous avez utilisé le même mot de passe** sur le site de France Titres et ailleurs, changez-le sur les autres services : le ministère n'a pas encore dit quelles données ont été prises.

La question ouverte est désormais le volume réel des données prises chez France Titres, que seule la notification à la CNIL et aux usagers permettra de connaître. D'ici là, la réouverture des sites du 4 janvier dira si la stratégie de coupure préventive annoncée par le Premier ministre devient la règle.

*Mise à jour du 01/01 : amendes.gouv.fr, le site de paiement des amendes de l'ANTAI, qui répondait encore dans la nuit, affiche une page de maintenance le 1er janvier à la mi-journée.*

## Sources

- [Ministère de l'Intérieur : « France Titres - Suspension temporaire du site des services en ligne à la suite d'un incident de sécurité », 31 décembre 2026](https://www.interieur.gouv.fr/actualites/communiques-de-presse/france-titres-suspension-temporaire-du-site-des-services-en-ligne-a-suite-dun-incident-de-securite)
- [DGFiP : avis d'indisponibilité des portails et d'impots.gouv.fr, du 31 décembre 2026 au 4 janvier 2027](https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4)
- [Ministère de l'Économie : accès illégitimes au service de consultation du plan cadastral, 28 décembre 2026](https://presse.economie.gouv.fr/acces-illegitimes-au-service-de-consultation-du-plan-cadastral-de-la-direction-generale-des-finances-publiques/)
- [Page d'accueil d'amendes.gouv.fr, en maintenance le 1er janvier 2027](https://www.amendes.gouv.fr/)
- [Sébastien Lecornu sur X, 30 décembre 2026](https://x.com/SebLecornu/status/2138227164684182004)
- [LCP (avec AFP) : le parquet de Paris relie les quatre attaques à un même auteur, 31 décembre 2026](https://lcp.fr/actualites/cyberattaques-les-enqueteurs-sur-la-piste-d-un-auteur-commun-deux-sites-publics)
- [LCP : le site de l'Assemblée nationale défiguré, 30 décembre 2026](https://lcp.fr/actualites/le-site-internet-de-l-assemblee-nationale-victime-d-une-cyberattaque-447444)
- [BFM Tech, repris par Shango : déclaration du ministère de l'Enseignement supérieur sur Parcoursup, 31 décembre 2026](https://www.shango.media/bfm-tv-aucune-donnee-personnelle-de-candidat-nest-concernee-victime-dune-cyberattaque-le-site-dinformation-publique-de-parcoursup-inaccessible-jusqua-la-semaine-prochaine-12196656)
- [franceinfo, repris par Shango : déclaration de Laurent Nuñez sur BFMTV, fermeture des sites de l'Intérieur et revendication du pirate, 31 décembre 2026](https://www.shango.media/france-info-apres-differentes-cyberattaques-tous-les-sites-ouverts-au-public-du-ministere-de-linterieur-fermes-durant-trois-jours-pour-effectuer-les-verifications-necessaires-12197070)
- [IT-Connect : analyse du fichier Parcoursup, 31 décembre 2026](https://www.it-connect.fr/parcoursup-piratage-site-information-decembre-2026/)
- [FrenchBreaches : revendication visant France Titres, 31 décembre 2026](https://frenchbreaches.com/alertes/france-titres-ants-piratage-permis-conduire-120-millions-mybjuaygp32c67he)
- [The Record : vague d'attaques en France et coupures bancaires en Europe, 31 décembre 2026](https://therecord.media/france-cyberattacks-website-offline)
