---
title: "ÉduConnect : le ministère confirme une fuite de données d'élèves partie d'une usurpation de compte"
coverTitle: "Fuite ÉduConnect"
coverKicker: "Éducation nationale · 14 avril 2026"
date: 2026-04-14
showHero: False
tags: ["Éducation nationale", "ÉduConnect", "Fuite de données", "Usurpation de compte", "Mineurs"]
summary: "Le 14 avril 2026, le ministère de l'Éducation nationale confirme une cyberattaque ayant exposé des données d'élèves via ÉduConnect, partie de l'usurpation du compte d'un personnel habilité fin 2025. Le groupe DumpSec revendique la mise en vente de données de 3,5 millions d'élèves, un chiffre non confirmé."
authors:
  - "gabin"
---

Le 14 avril 2026, le ministère de l'Éducation nationale confirme dans un communiqué une « cyberattaque ciblée » ayant entraîné la fuite de données personnelles d'élèves, dont le nombre exact est « en cours d'évaluation ». Deux jours plus tôt, le groupe cybercriminel DumpSec revendiquait la mise en vente de données de plus de 3,5 millions d'élèves, principalement mineurs, ainsi que de 7,2 millions de bulletins scolaires et 400 000 rapports ASSR2, des volumes non confirmés par le ministère.

![Chronologie des incidents au ministère de l'Éducation nationale, de fin 2025 au 14 avril 2026](chronologie.png)

## Une usurpation de compte fin 2025

L'incident touche ÉduConnect, le compte unique qui donne accès aux services numériques de l'école au lycée. Il trouve son origine dans l'usurpation d'identité du compte d'un personnel habilité fin 2025, qui a ouvert un accès frauduleux au service de gestion des comptes des élèves, annexe à ÉduConnect. Une faille de ce service, identifiée en décembre 2025 puis corrigée, a été exploitée peu avant sa résolution : l'attaquant a pu télécharger des données au-delà de l'établissement initialement visé.

Les données concernées sont le prénom, le nom, l'identifiant ÉduConnect, l'établissement et la classe, l'adresse e-mail si elle est renseignée, et le code d'activation pour les comptes non encore activés. Le ministère ne mentionne pas de bulletins scolaires dans cette liste.

![Extrait du communiqué du ministère du 14 avril 2026](communique-ministere.png)
*Le [communiqué du ministère de l'Éducation nationale](https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-eleves-de-l-education-nationale-504443) du 14 avril 2026.*

## Un premier incident en mars

Le 24 mars, le ministère annonçait un autre incident : un accès frauduleux à COMPAS, le système de gestion des stagiaires, qui aurait eu lieu le 15 mars par usurpation d'un compte externe. Environ 243 000 agents étaient concernés (identité, coordonnées, périodes d'absence). Dans les deux cas, l'ANSSI et la CNIL ont été saisies.

## Ce qu'il faut faire

Selon le ministère, les comptes déjà activés ne sont pas compromis. Pour les autres, les codes d'accès ont été réinitialisés et les comptes non distribués bloqués ; le ministère a engagé un renforcement de la sécurité d'accès par double authentification. FrenchBreaches recommande de changer son mot de passe en cas de doute, de ne pas le réutiliser ailleurs et de se méfier des e-mails et SMS suspects.

Le ministère n'a confirmé ni les volumes revendiqués par DumpSec ni la présence de bulletins scolaires dans les données exfiltrées : les investigations se poursuivent pour circonscrire le périmètre exact de la fuite.

## Sources

- [Communiqué du ministère du 14 avril 2026 : incident affectant les données de certains élèves](https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-eleves-de-l-education-nationale-504443)
- [Communiqué du ministère du 24 mars 2026 : incident affectant les données de certains personnels (COMPAS)](https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-personnels-de-l-education-nationale-470657)
- [Page ÉduConnect du ministère : un compte unique pour suivre la scolarité](https://www.education.gouv.fr/educonnect-un-compte-unique-pour-suivre-et-accompagner-la-scolarite-de-mon-enfant-455196)
- [FrenchBreaches : alerte EduConnect, publication initiale du 12 avril 2026](https://frenchbreaches.com/alertes/educonnect-mnw545yji0dchbbduil)
- [RTL : cyberattaque à l'Éducation nationale, 14 avril 2026](https://www.rtl.fr/actu/justice-faits-divers/cyberattaque-a-l-education-nationale-des-donnees-personnelles-d-eleves-derobees-7900623916)
