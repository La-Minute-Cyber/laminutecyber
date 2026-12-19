---
title: "chimera-sandbox-extensions : un paquet PyPI piégé pour voler les secrets des développeurs"
coverTitle: "Paquet PyPI piégé"
coverKicker: "chimera-sandbox-extensions"
date: 2025-06-16
tags: ["PyPI", "Malware", "Supply chain", "CI/CD"]
summary: "JFrog a repéré sur PyPI un faux module d'extension pour Chimera Sandbox. Installé 143 fois, il récupérait jetons AWS, variables de CI/CD et configurations d'entreprise."
authors:
  - "lucas"
---

Les chercheurs de JFrog ont signalé un paquet malveillant sur PyPI, `chimera-sandbox-extensions`. Il se présentait comme un module complémentaire de Chimera Sandbox, un outil open source publié par Grab pour expérimenter des solutions de machine learning. Le paquet a été téléchargé 143 fois avant d'être retiré.

![Page PyPI du paquet](pylib.png)
*La page du paquet sur PyPI, sans aucune description. Source : JFrog.*

## Comment il fonctionnait

À l'installation, le paquet calcule un nom de domaine à partir d'un algorithme (DGA), ce qui évite d'écrire en dur une adresse facile à bloquer. Il contacte ce domaine pour obtenir un jeton, puis s'en sert pour télécharger un second programme en Python, chargé de collecter :

- les jetons et fichiers de configuration AWS ;
- les variables d'environnement de CI/CD ;
- les fichiers de configuration Zscaler et les reçus JAMF (l'outil de gestion des Mac en entreprise) ;
- les informations Git locales, l'adresse IP publique et des informations sur le système.

Les données partent vers le serveur de l'attaquant, qui décide ensuite si la machine vaut la peine d'aller plus loin. JFrog n'a pas pu récupérer la charge finale.

## Ce que ça dit des cibles

La liste des fichiers recherchés montre que le paquet visait des postes de développeurs en entreprise : des Mac gérés par JAMF, derrière Zscaler, avec un accès à AWS et aux pipelines. Avec ce genre d'accès, l'attaquant peut s'introduire dans l'infrastructure cloud ou dans la chaîne de build d'une organisation.

## Ce qu'il faut faire

Si le paquet a été installé quelque part, considérez les secrets présents sur la machine comme compromis et faites-les tourner (AWS, CI/CD, Git). Plus largement, pour installer un paquet au nom proche d'un outil connu, vérifiez qu'il est publié par le même mainteneur que le projet d'origine. En entreprise, un miroir PyPI interne avec une liste de paquets autorisés limite ce risque.

## Sources

- [Analyse de JFrog](https://jfrog.com/blog/chimera-sandbox-extensions-malware-threatens-pypi-users/)
