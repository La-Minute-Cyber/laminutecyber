---
title: "GESBAC : intrusion chez l'éditeur d'un logiciel de gestion des déchets, 49 collectivités concernées"
coverTitle: "Intrusion chez GESBAC"
coverKicker: "Déchèteries · 10-11 décembre 2026"
date: 2026-12-18
showHero: False
tags: ["Cyberattaque", "Collectivités territoriales", "GESBAC", "Sous-traitant", "Données personnelles", "Hameçonnage"]
summary: "Les 10 et 11 décembre, des attaquants ont accédé aux serveurs de GESBAC, qui héberge le logiciel de gestion des déchets de 49 collectivités. Identités, coordonnées, passages en déchèterie et plaques d'immatriculation ont pu être consultés ; aucun vol n'est constaté à ce stade."
authors:
  - "gabin"
---

Les 10 et 11 décembre, une intrusion a touché les serveurs de GESBAC, une société qui édite et héberge un logiciel de gestion de la collecte des déchets et des déchèteries. Dans un communiqué publié le 16 décembre, l'Interco Normandie Sud Eure indique que 49 collectivités françaises utilisatrices du logiciel sont concernées. Aucun vol de données n'a été constaté, mais il « ne peut cependant pas être totalement exclu que des données aient été consultées ».

![Les données d'un usager conservées dans le logiciel, de l'inscription à la facturation](donnees-usager.png)

## Ce que contient le logiciel

Pour gérer les bacs, les tournées et l'accès aux déchèteries, le logiciel conserve beaucoup d'informations sur chaque foyer : identité, adresse, e-mail et téléphone, mais aussi la carte d'accès, l'historique des passages en déchèterie, la plaque d'immatriculation du véhicule et la signature donnée à la livraison d'un bac. Aucune coordonnée bancaire ni donnée de santé n'est concernée, selon l'Interco.

![Extrait du communiqué de l'Interco Normandie Sud Eure](communique-interco.png)
*Le [communiqué de l'Interco Normandie Sud Eure](https://www.normandiesudeure.fr/actualites/communique/), publié le 16 décembre 2026.*

Le communiqué évoque une faille dans un logiciel de Microsoft, rendue publique début décembre et exploitée dans le monde entier, qui a touché « plusieurs milliers d'organismes ». Il ne nomme ni le logiciel ni la faille. GESBAC a fermé l'accès des attaquants, corrigé la faille, changé tous les mots de passe et prévoit de reconstruire entièrement ses serveurs d'ici le 12 janvier 2027. L'éditeur et l'Interco ont déclaré l'incident à la CNIL.

La liste des 49 collectivités n'est pas publiée. Dieppe-Maritime et le Grand Albigeois ont aussi prévenu leurs usagers. Selon FrenchBreaches, qui cite le communiqué du Grand Albigeois, les investigations ont surtout relevé, sur deux serveurs, du minage de cryptomonnaie et la récupération de mots de passe techniques.

## Ce qu'il faut faire

Si votre collectivité vous a écrit, le risque principal est l'hameçonnage : un faux message qui cite votre adresse ou votre badge de déchèterie paraîtra crédible. L'Interco rappelle qu'elle ne demande jamais de coordonnées bancaires ni de mot de passe par e-mail, SMS ou téléphone. Un SMS suspect se transfère gratuitement au 33 700, et cybermalveillance.gouv.fr aide les victimes.

Chaque collectivité reste responsable des données de ses usagers, même hébergées chez l'éditeur. Après Gironde Numérique et Mégalis Bretagne début décembre, c'est un nouveau prestataire commun à de nombreuses collectivités qui est touché ce mois-ci.

## Sources

- [Communiqué de l'Interco Normandie Sud Eure](https://www.normandiesudeure.fr/actualites/communique/)
- [FrenchBreaches : le Grand Albigeois touché via GESBAC](https://frenchbreaches.com/en/alertes/grand-albigeois-cyberattack-gesbac-data-leak-mxtsv0txh52u20mzvag)
- [LeMagIT : Cyberhebdo du 18 décembre 2026 (Dieppe-Maritime)](https://www.lemagit.fr/actualites/366656093/Cyberhebdo-du-18-decembre-2026)
