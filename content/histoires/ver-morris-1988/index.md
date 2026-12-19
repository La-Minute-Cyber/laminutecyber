---
title: "Le ver Morris : le 2 novembre 1988, des milliers de machines infectées en quelques heures"
coverTitle: "Ver Morris"
coverKicker: "2 novembre 1988"
date: 2025-11-03
showHero: false
tags: ["Ver", "Morris", "Internet", "Histoire", "CERT/CC"]
summary: "Le 2 novembre 1988, un ver écrit par un doctorant de Cornell infecte des milliers de machines en quelques heures. Sa condamnation est la première fédérale pour un ver, et l'incident voit naître le CERT/CC."
authors:
  - "gabin"
---

Le 2 novembre 1988 au soir, un programme lancé depuis une machine du MIT se propage sur Internet. Son auteur, Robert Tappan Morris, doctorant à Cornell, a choisi le MIT pour dissimuler son origine, selon la cour qui le jugera. En quelques heures, des milliers de machines sont infectées sur un réseau de plus de 60 000 ordinateurs. Les estimations vont jusqu'à 6 000 machines, chiffre que le GAO juge incertain. Premier programme à se répandre seul sur un réseau.

![Chronologie du ver Morris, de son lancement à sa condamnation](chronologie.png)

## Trois portes d'entrée

Le ver ne touche que les VAX et stations Sun-3 sous UNIX BSD. Il entre par le mode « debug » de sendmail (exécution de commandes à distance), par un débordement de mémoire dans fingerd — la fonction `gets` ne vérifie pas la taille de l'entrée —, par des mots de passe devinés via un dictionnaire de 432 mots, et par les relations de confiance entre machines (rsh, rexec, `.rhosts`). Une fois en place, il se cache et recommence ailleurs.

## Le un-sur-sept qui fait tout dérailler

Pour passer inaperçu, le ver demande à chaque machine si une copie y tourne déjà et s'abstient de se dupliquer. Pour déjouer les faux « oui », il se copie tout de même une fois sur sept. Les machines accumulent les copies jusqu'à épuiser mémoire ou table des processus, et tombent en panne. Surpris par la vitesse de réplication, Morris fait envoyer depuis Harvard un message anonyme pour tuer le ver ; le réseau saturé, il arrive trop tard.

## Condamnation et naissance du CERT/CC

Le ver ne détruit aucune donnée, constate le GAO, mais immobilise universités, laboratoires et sites militaires non classifiés (200 $ à plus de 53 000 $ de coût par installation). Condamné le 16 mai 1990 au titre du Computer Fraud and Abuse Act de 1986, Morris écope de trois ans de probation, 400 heures de travaux d'intérêt général et 10 050 $ d'amende ; l'appel est rejeté en mars 1991. Le GAO relevait en 1989 qu'aucune poursuite fédérale pour un ver n'avait encore abouti. Puis la DARPA charge le SEI de créer le CERT/CC, centre de réponse aux incidents.

![Extrait de l'arrêt de la cour d'appel](arret-morris.png)
*Paragraphe 13 de l'[arrêt de la cour d'appel](https://law.resource.org/pub/us/case/reporter/F2/928/928.F2d.504.90-1336.774.html), United States v. Morris, 928 F.2d 504 (2e Cir., 1991).*

## Sources

- [Arrêt United States v. Morris, 928 F.2d 504 (2e Cir., 1991)](https://law.resource.org/pub/us/case/reporter/F2/928/928.F2d.504.90-1336.774.html)
- [GAO, Computer Security: Virus Highlights Need for Improved Internet Management, IMTEC-89-57 (1989)](https://www.gao.gov/products/imtec-89-57)
- [RFC 1135, The Helminthiasis of the Internet (1989)](https://www.rfc-editor.org/rfc/rfc1135)
- [E. Spafford, The Internet Worm Program: An Analysis, CSD-TR-823 (1988)](https://spaf.cerias.purdue.edu/tech-reps/823.pdf)
- [M. Eichin et J. Rochlis, With Microscope and Tweezers : chronologie (MIT, 1989)](https://web.mit.edu/people/eichin/virus/chronology.html)
- [SEI, Fostering Growth in Professional Cyber Incident Management (création du CERT/CC)](https://www.sei.cmu.edu/history-of-innovation/fostering-growth-in-professional-cyber-incident-management/)
