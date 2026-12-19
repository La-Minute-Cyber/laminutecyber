---
title: "DGFiP : le rapport de l'ANSSI détaille deux exfiltrations passées inaperçues"
coverTitle: "DGFiP et ANSSI"
coverKicker: "ANSSI · 29 septembre 2026"
date: 2026-09-29
showHero: False
tags: ["ANSSI", "DGFiP", "France", "Fuite de données", "Détection"]
summary: "Publié le 29 septembre 2026, le rapport d'incident de l'ANSSI sur les cyberattaques contre la DGFiP conclude qu'aucune des deux exfiltrations de données n'a été détectée, malgré des signaux visibles : identifiants volés, portail non supervisé, volumes anormaux."
authors:
    - "gabin"
---

Le 29 septembre, l'ANSSI a publié le rapport d'incident remis au Premier ministre le 24 sur les cyberattaques ayant touché la Direction générale des finances publiques (DGFiP) entre mai et août 2026. Conclusion principale : aucune des deux exfiltrations de données n'a été détectée, ni par la DGFiP ni par l'Agence.

## Des identifiants volés et un portail non supervisé

L'attaquant, qui se fait appeler Zerobytes, a utilisé pendant trois mois des dizaines d'identifiants d'agents, probablement volés par des logiciels espions sur des postes non administrés par la DGFiP, et la compromission du ministère de l'Éducation nationale pour accéder au réseau interministériel de l'État (RIE). Le 12 août, il revendique le vol de données d'impots.gouv.fr ; le 13, il en publie le détail — près de 353 000 particuliers et 252 000 professionnels — et revendique des données cadastrales, exfiltrées entre le 27 juillet et le 8 août via le compte d'un géomètre-expert au poste compromis.

## Onze gigaoctets sans alerte

![Chronologie des signaux manqués et des deux exfiltrations non détectées](chronologie.png)

Entre le 22 et le 25 juin, les sessions d'exfiltration sur l'application E-Contact représentent 11 Go de données échangées via le portail ADER, que le SOC de la DGFiP ne supervisait pas : aucune alerte. Le 24 juin, le SOC réinitialise le mot de passe du compte utilisé, mais la session active se poursuit. Entre le 21 et le 23 juillet, 3 Go de plus. Connexions nocturnes, IP de VPN ou localisées en Inde, scraping : aucun mécanisme n'a corrélé ces signaux, et les sondes de l'ANSSI, mal placées, n'ont rien détecté.

![Annonce de la publication du rapport sur cyber.gouv.fr](annonce-anssi.png)
*L'[annonce de l'ANSSI](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/), publiée le 29 septembre 2026.*

## Ce que le rapport recommande

Le plan d'action défini avec la DGFiP prévoit d'étendre la supervision à toutes les applications métier, de généraliser l'authentification multifacteur — un code par email ne suffit pas si la messagerie s'ouvre avec le seul mot de passe —, de révoquer les sessions actives lors des réinitialisations et de filtrer les flux du RIE. L'ANSSI juge l'attaque peu sophistiquée : la leçon pour toute organisation est de vérifier que chaque portail exposé est supervisé et qu'une réinitialisation coupe l'accès en cours.

## Sources

- [Rapport d'incident de l'ANSSI sur la DGFiP (PDF, 23 septembre 2026)](https://cyber.gouv.fr/documents/821/20260923_NP_TLPCLEAR_ANSSI_Rapport_incident_DGFIP.pdf)
- [Annonce de publication du rapport, ANSSI, 29 septembre 2026](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)
