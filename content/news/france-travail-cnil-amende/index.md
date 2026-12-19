---
title: "La CNIL inflige 5 millions d'euros d'amende à France Travail"
coverTitle: "France Travail"
coverKicker: "CNIL · 22 janvier 2026"
date: 2026-01-22
showHero: False
tags: ["CNIL", "RGPD", "France Travail", "Violation de données", "Authentification"]
summary: "Le 22 janvier 2026, la CNIL a infligé 5 millions d'euros d'amende à France Travail pour ne pas avoir protégé les données des demandeurs d'emploi. L'intrusion de 2024 est passée par des comptes de conseillers usurpés, des habilitations trop larges et des journaux insuffisamment surveillés."
authors:
    - "gabin"
---

Le 22 janvier 2026, la formation restreinte de la CNIL a infligé une amende de 5 millions d'euros à France Travail (anciennement Pôle emploi), pour ne pas avoir assuré la sécurité des données des personnes en recherche d'emploi. En cause : une intrusion au premier trimestre 2024, où des attaquants sont entrés dans son système d'information par ingénierie sociale, en usurpant des comptes de conseillers de CAP EMPLOI.

![La chaîne de l'intrusion dans le système d'information de France Travail](attaque.png)

## Trois manquements à l'article 32 du RGPD

L'article 32 du RGPD impose des mesures de sécurité adaptées aux risques : une obligation de moyens. La CNIL en relève trois manquements. L'authentification qui permettait aux conseillers de CAP EMPLOI d'accéder au système n'était pas assez robuste. La journalisation était insuffisante pour détecter les comportements anormaux. Enfin, les habilitations de ces comptes étaient définies trop largement : les conseillers pouvaient accéder aux données de personnes qu'ils n'accompagnaient pas, ce qui a élargi le volume de données accessibles aux attaquants. Pour fixer le montant, la CNIL a retenu que la plupart des mesures adéquates avaient été identifiées dans les analyses d'impact de France Travail, sans être mises en œuvre.

![Extrait du communiqué de la CNIL](communique-cnil.png)
*Le [communiqué de la CNIL](https://www.cnil.fr/fr/violation-de-donnees-sanction-5millions-france-travail), publié le 29 janvier 2026.*

## Ce qui a été accessible

Les attaquants ont accédé aux données de toutes les personnes inscrites au cours des vingt dernières années, et de celles ayant un espace candidat sur francetravail.fr : numéros de sécurité sociale, adresses e-mail et postales, numéros de téléphone. Ils n'ont en revanche pas accédé aux dossiers complets des demandeurs d'emploi, qui peuvent comprendre des données de santé.

## Une amende plafonnée et une injonction sous astreinte

France Travail étant un établissement public, l'amende ne se calcule pas sur un chiffre d'affaires mais dans une fourchette plafonnée à 10 millions d'euros pour un manquement à la sécurité des données. La CNIL a en outre enjoint à l'organisme de justifier des mesures correctrices selon un calendrier précis, sous peine d'une astreinte de 5 000 euros par jour de retard. Reste à vérifier que ces mesures seront cette fois effectivement déployées : sur le papier, France Travail les avait déjà identifiées.

## Sources

- [Communiqué de la CNIL : sanction de 5 millions d'euros à l'encontre de France Travail](https://www.cnil.fr/fr/violation-de-donnees-sanction-5millions-france-travail), 29 janvier 2026
