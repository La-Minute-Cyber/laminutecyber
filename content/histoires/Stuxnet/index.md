---
title: "Stuxnet : le ver qui a saboté les centrifugeuses iraniennes"
coverTitle: "Stuxnet"
date: 2025-07-16
showHero: false
tags: ["Stuxnet", "Iran", "Malware", "Systèmes industriels"]
summary: "Découvert en 2010, Stuxnet a été le premier logiciel malveillant connu conçu pour détruire du matériel physique. Retour sur son fonctionnement et ce qu'il a changé."
authors:
  - "lucas"
---

En juin 2010, une petite société antivirus biélorusse, VirusBlokAda, signale un ver étrange qui se propage par clé USB. Les analyses de Symantec, Kaspersky et du chercheur allemand Ralph Langner montrent dans les mois suivants qu'il ne vise ni les mots de passe ni l'argent, mais un type très précis d'installation industrielle : les centrifugeuses d'enrichissement d'uranium de Natanz, en Iran.

## Comment il fonctionnait

Les centrifugeuses de Natanz sont pilotées par des automates Siemens S7, programmés depuis des PC Windows avec le logiciel Step 7. Stuxnet visait toute cette chaîne :

1. **Atteindre le réseau isolé.** L'usine n'était pas reliée à Internet. Le ver se propageait par clés USB et par le réseau local, en exploitant quatre failles Windows inconnues à l'époque (des *zero-days*), un nombre jamais vu dans un seul logiciel malveillant.
2. **Passer pour légitime.** Ses pilotes étaient signés avec des certificats volés à deux fabricants taïwanais, Realtek et JMicron.
3. **Vérifier la cible.** Sur une machine avec Step 7, il examinait la configuration des automates. Il ne passait à l'attaque que s'il reconnaissait l'installation recherchée. Partout ailleurs, il restait inactif.
4. **Saboter discrètement.** Il modifiait par moments la vitesse de rotation des centrifugeuses pour les user prématurément, tout en renvoyant aux opérateurs des valeurs normales enregistrées auparavant.

## Les effets

D'après les estimations de l'Institute for Science and International Security, environ un millier de centrifugeuses ont dû être remplacées à Natanz entre fin 2009 et début 2010. L'effet a été de ralentir le programme d'enrichissement, sans l'arrêter.

Le ver a fini par se répandre bien au-delà de l'Iran, sur des dizaines de milliers de machines, ce qui a permis sa découverte. En 2012, le *New York Times* a rapporté, d'après des sources officielles, qu'il s'agissait d'une opération américano-israélienne baptisée « Olympic Games », lancée sous George W. Bush et poursuivie par Barack Obama. Aucun des deux pays ne l'a reconnu officiellement.

## Ce qu'il a changé

Stuxnet a montré qu'un code informatique pouvait provoquer des dégâts physiques, et que l'isolement d'un réseau ne suffit pas à le protéger. Il a été suivi par d'autres attaques contre des systèmes industriels, comme Industroyer contre le réseau électrique ukrainien en 2016 ou Triton contre des systèmes de sécurité d'une usine pétrochimique en 2017.

Pour aller plus loin, cette [vidéo de vulgarisation](https://www.youtube.com/watch?v=KCgseiMtnuc) raconte toute l'histoire, et l'épisode de *Darknet Diaries* consacré à Stuxnet est une bonne écoute.

## Sources

- [W32.Stuxnet Dossier (Symantec)](https://www.security.com/threat-intelligence/stuxnet-dossier-espionage)
- [Stuxnet Malware and Natanz (ISIS, PDF)](http://isis-online.org/uploads/isis-reports/documents/stuxnet_update_15Feb2011.pdf)
