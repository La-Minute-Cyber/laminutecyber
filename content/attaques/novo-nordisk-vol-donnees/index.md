---
title: "Novo Nordisk : FulcrumSec revendique un vol de 1,3 To de données"
coverTitle: "Novo Nordisk"
coverKicker: "Vol de données · 15 juin 2026"
date: 2026-06-15
showHero: False
tags: ["Novo Nordisk", "Fuite de données", "Extorsion", "FulcrumSec", "Essais cliniques"]
summary: "Le 11 juin 2026, le fabricant d'Ozempic et de Wegovy révèle un incident informatique avec copie de données non publiques. Le groupe FulcrumSec revendique 1,3 To dérobés et une rançon de 25 millions de dollars restée sans paiement, selon DataBreaches.net."
authors:
  - "gabin"
---

Le 11 juin 2026, Novo Nordisk, le groupe pharmaceutique danois derrière Ozempic et Wegovy, révèle un incident de sécurité informatique : des attaquants ont accédé à une partie limitée de ses systèmes internes et copié des données non publiques, dont des données personnelles. L'entreprise dit avoir mis certains systèmes hors ligne et contacté les autorités ; son activité cœur n'est pas impactée. Quatre jours plus tard, DataBreaches.net publie le récit de FulcrumSec, qui revendique l'attaque et affirme que sa rançon de 25 millions de dollars est restée sans paiement.

![Chronologie de l'incident Novo Nordisk, de mars au 15 juin 2026](chronologie.png)

## Un jeton GitHub exposé, selon les attaquants

Selon FulcrumSec, l'intrusion aurait commencé en mars via un jeton d'accès GitHub à privilèges élevés, exposé dans du JavaScript côté client sur un sous-domaine. Le groupe dit y être resté deux mois et demi, rebondissant de dépôt en dépôt pour trouver des identifiants. Le 1er juin, il aurait envoyé un e-mail de rançon avec, en pièce jointe, une liste de 700 717 fichiers totalisant 1,3 To : recherche pharmaceutique, structures de molécules, modèles d'IA internes. Autant d'affirmations que Novo Nordisk n'a pas confirmées.

![Extrait du communiqué de Novo Nordisk du 11 juin 2026](communique-novo-nordisk.png)
*Le [communiqué de Novo Nordisk](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=916571) du 11 juin 2026.*

## Des dossiers d'essais cliniques pseudonymisés

Côté patients, l'entreprise confirme un volume limité de données issues d'essais cliniques, pseudonymisées : identifiant aléatoire, sexe, année de naissance, biomarqueurs, données de santé et habitudes de vie (tabac, alcool, IMC), sans nom ni identifiant direct. DataBreaches.net rapporte environ 11 500 participants concernés, pour l'essentiel dans l'essai SELECT sur le semaglutide. Novo Nordisk estime que ces données ne permettent pas d'identifier les participants ; DataBreaches rappelle qu'une pseudonymisation reste réversible si la table de correspondance fuit. Des professionnels de santé sont aussi touchés : nom, e-mail, téléphone et WhatsApp, avec un risque de phishing ciblé.

## Ce qu'il faut faire

Rien à faire pour les patients, selon l'entreprise, qui recommande la vigilance. Pour les entreprises, la leçon porte sur les secrets : un jeton exposé dans du code côté client est lisible par tous. Cherchez les jetons dans vos bundles JavaScript et vos dépôts publics, révoquez-les et limitez leurs privilèges. Novo Nordisk n'a pas dit si les données seraient publiées ; FulcrumSec annonçait vouloir rendre public son rapport.

## Sources

- [Communiqué de Novo Nordisk](https://www.novonordisk.com/news-and-media/news-and-ir-materials/news-details.html?id=916571) (11 juin 2026)
- [Page « Incident update » et lettres aux patients et aux professionnels de santé](https://www.novonordisk.com/news-and-media/latest-news/incident-update.html) (11 juin 2026)
- [DataBreaches.net : récit de FulcrumSec et demande de rançon](https://databreaches.net/2026/06/15/scoop-fulcrumsec-leaks-novo-nordisk-data-after-25m-demand-goes-unpaid/) (15 juin 2026)
