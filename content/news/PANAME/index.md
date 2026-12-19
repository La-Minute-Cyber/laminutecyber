---
title: "PANAME : la CNIL et l'ANSSI veulent un outil pour tester les fuites de données des modèles d'IA"
coverTitle: "PANAME"
date: 2025-06-25
showHero: False
tags: ["RGPD", "IA", "CNIL", "ANSSI"]
summary: "La CNIL, l'ANSSI, le PEReN et le projet de recherche IPoP lancent PANAME, une bibliothèque open source pour vérifier si un modèle d'IA laisse fuiter les données personnelles de son entraînement."
authors:
    - "lucas"
---

La CNIL a annoncé en juin le lancement de PANAME (Privacy Auditing of AI Models), un projet mené avec l'ANSSI, le PEReN (le pôle d'expertise de la régulation numérique de l'État) et le projet de recherche IPoP. L'objectif est de produire en 18 mois une bibliothèque logicielle open source pour auditer la confidentialité des modèles d'IA.

## Le problème

Un modèle entraîné sur des données personnelles peut parfois les restituer, ou permettre de deviner si une personne donnée figurait dans le jeu d'entraînement (« attaque par inférence d'appartenance »). En décembre 2024, le Comité européen de la protection des données a rappelé qu'un modèle entraîné sur des données personnelles ne peut pas être considéré comme anonyme par défaut : il faut le démontrer.

Pour le démontrer, il existe de nombreux travaux de recherche, mais peu d'outils utilisables en pratique. Les implémentations sont éparses, expérimentales et rarement adaptées à un audit en entreprise ou dans une administration.

## Qui fait quoi

- le PEReN développe la bibliothèque ;
- l'ANSSI apporte son expertise en cybersécurité et en attaques sur les modèles ;
- IPoP assure la direction scientifique ;
- la CNIL pilote le projet et précise le cadre juridique.

Des tests sont prévus avec des administrations et des entreprises pour valider l'outil sur des cas réels.

## Pourquoi c'est utile

Pour un DPO ou une équipe sécurité, la question « notre modèle laisse-t-il fuiter des données ? » n'a aujourd'hui pas de réponse outillée et reproductible. Si PANAME tient ses promesses, il pourra servir de base commune aux audits, et peut-être de référence pour les contrôles de la CNIL.

## Sources

- [Annonce de la CNIL](https://www.cnil.fr/fr/paname-un-partenariat-pour-laudit-de-la-confidentialite-des-modeles-dia)
- [Le PEReN](https://www.peren.gouv.fr/)
