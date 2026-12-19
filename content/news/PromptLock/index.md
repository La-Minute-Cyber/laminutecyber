---
title: "PromptLock, le « premier ransomware à IA », était un prototype universitaire"
coverTitle: "PromptLock"
date: 2025-09-01
showHero: False
tags: ["Ransomware", "IA", "ESET", "Malware"]
summary: "ESET a signalé un ransomware qui génère son code avec un modèle de langage. Il s'agissait en fait d'une preuve de concept de chercheurs de NYU, mais le principe a de quoi intéresser les défenseurs."
authors:
    - "lucas"
---

Le 26 août, les chercheurs d'ESET ont présenté PromptLock comme « le premier ransomware connu propulsé par l'IA ». Dans la foulée, The Register a révélé que le programme avait été envoyé sur VirusTotal par une équipe de la NYU Tandon School of Engineering, qui l'avait conçu comme une preuve de concept dans le cadre d'une étude baptisée « Ransomware 3.0 », non fonctionnelle en dehors de son laboratoire.

## Comment il fonctionne

PromptLock est écrit en Go. Il ne contient pas de modèle d'IA : il se connecte, via l'API d'Ollama, à un serveur qui fait tourner gpt-oss-20b, le modèle ouvert d'OpenAI. Des prompts écrits en dur demandent au modèle de produire des scripts Lua, qui sont ensuite exécutés sur la machine pour :

- parcourir le système de fichiers et repérer les fichiers intéressants ;
- exfiltrer une partie des données ;
- chiffrer les fichiers avec l'algorithme SPECK (128 bits).

Les scripts Lua fonctionnent sous Windows, Linux et macOS. Le prototype prévoit aussi de rédiger une note de rançon adaptée selon qu'il tombe sur un poste personnel, un serveur ou un automate industriel. La destruction de données n'était pas implémentée.

## Pourquoi c'est intéressant malgré tout

Le code malveillant est généré à chaque exécution : deux machines infectées ne verront pas exactement les mêmes scripts. Les indicateurs de compromission classiques (empreintes de fichiers, signatures) deviennent moins utiles, ce qui pousse vers la détection comportementale : un processus qui lit massivement des fichiers puis les réécrit reste suspect, quel que soit le code qui le fait.

Le revers pour l'attaquant : il faut un accès à un modèle, donc un serveur joignable depuis la machine infectée. Ce trafic vers une API Ollama est lui-même un signal détectable.

## Sources

- [Analyse d'ESET](https://www.welivesecurity.com/en/ransomware/first-known-ai-powered-ransomware-uncovered-eset-research/)
- [The Register sur l'origine universitaire du prototype](https://www.theregister.com/2025/08/26/first_aipowered_ransomware_spotted_by/)
