---
title: "Salesforce : un faux support IT au téléphone pour siphonner les données clients"
coverTitle: "Vishing Salesforce"
coverKicker: "UNC6040"
date: 2025-06-04
showHero: False
tags: ["Vishing", "Ingénierie sociale", "Salesforce"]
summary: "Google décrit une campagne d'UNC6040 : un appel d'un faux support suffit à faire autoriser une version piégée de Data Loader, qui aspire ensuite les données Salesforce de l'entreprise."
authors:
    - "lucas"
---

Le Google Threat Intelligence Group (GTIG) a publié le 4 juin un rapport sur UNC6040, un groupe qui a volé les données Salesforce d'une vingtaine d'organisations en Europe et en Amérique. Aucune faille de Salesforce n'a été utilisée : tout passe par un coup de téléphone.

## Le scénario

1. Un employé reçoit un appel d'un prétendu technicien du support informatique, qui l'aide à résoudre un faux problème.
2. Au cours de l'appel, il lui demande d'ouvrir la page de Salesforce qui sert à connecter une application, et d'y saisir un code. L'employé autorise ainsi une version modifiée de Data Loader, l'outil officiel d'import et d'export de données de Salesforce, souvent renommée pour paraître légitime.
3. L'application dispose alors des droits de l'employé et exporte les données de l'organisation par l'API.
4. Les attaquants s'appuient aussi sur de fausses pages de connexion Okta pour récupérer des identifiants, puis rebondissent vers d'autres services, comme Microsoft 365.

L'extorsion vient parfois des mois plus tard, ce qui laisse penser que les données sont revendues ou passées à d'autres groupes. Google relève des points communs avec la mouvance « The Comm », dont fait partie Scattered Spider.

## Ce qu'il faut faire

Le levier principal se trouve dans la configuration de Salesforce :

- réserver les permissions « API Enabled » et « Manage Connected Apps » à quelques comptes ;
- n'autoriser que des applications connectées validées en interne, et bloquer les autres ;
- restreindre les connexions aux plages IP de l'entreprise ;
- surveiller les exports massifs et les nouvelles applications connectées.

Côté utilisateurs, une règle simple à faire passer : le support ne demande jamais de saisir un code ou d'autoriser une application au téléphone. En cas de doute, on raccroche et on rappelle le numéro interne habituel.

## Sources

- [Rapport du GTIG](https://cloud.google.com/blog/topics/threat-intelligence/voice-phishing-data-extortion)
- [Guide de sécurité Salesforce](https://help.salesforce.com/s/articleView?id=xcloud.security_overview.htm&type=5)
