---
title: "Puces Airoha : des écouteurs Bluetooth Sony, Marshall ou JBL pilotables à distance"
coverTitle: "Puces Airoha"
date: 2025-07-01
showHero: False
tags: ["Bluetooth", "Objets connectés", "CVE", "Airoha"]
summary: "Des chercheurs d'ERNW ont trouvé trois failles dans les puces Bluetooth Airoha, présentes dans des dizaines de modèles d'écouteurs. Une personne à portée peut lire la mémoire du casque et se faire passer pour lui auprès du téléphone."
coverKicker: "CVE-2025-20700 à 20702"
authors:
    - "lucas"
---

Les chercheurs d'ERNW ont présenté à la conférence TROOPERS trois vulnérabilités (CVE-2025-20700, 20701 et 20702) dans les puces Bluetooth du fabricant taïwanais Airoha. Ces puces équipent des écouteurs, casques et enceintes de nombreuses marques, parfois sans que la marque le mette en avant.

## Ce qui ne va pas

Les puces exposent, en Bluetooth classique comme en Bluetooth Low Energy, un protocole de débogage propriétaire qui ne demande aucune authentification ni appairage. Une personne à une dizaine de mètres peut s'en servir pour lire et écrire la mémoire vive et la mémoire flash de l'appareil.

Dans la mémoire, on trouve notamment les clés qui lient le casque au téléphone. Avec elles, un attaquant peut se faire passer pour le casque auprès du téléphone, puis utiliser le profil « mains libres » pour passer un appel ou écouter ce que capte le micro du téléphone. Les chercheurs estiment aussi qu'une attaque pourrait en théorie se propager d'un appareil à l'autre en réécrivant le firmware.

![Exemple d'exploitation](exemple.png)
*Lecture des informations d'un casque vulnérable. Source : ERNW.*

## Qui est concerné

Les chercheurs ont confirmé la présence des failles sur des modèles Sony (WH-1000XM4/5/6, WF-1000XM3/4/5, LinkBuds S…), Marshall (Major V, Minor IV, Motif II, Acton III…), Bose (QuietComfort Earbuds), JBL (Live Buds 3, Endurance Race 2), Jabra (Elite 8 Active), Beyerdynamic ou Teufel. La liste n'est pas exhaustive.

Airoha a envoyé un SDK corrigé aux fabricants le 4 juin, mais au moment de la publication, aucun firmware corrigé n'était encore disponible pour les modèles testés.

## Faut-il s'inquiéter

Pour la plupart des gens, peu : il faut être physiquement proche de la cible, l'attaque demande un vrai savoir-faire et la prise de contrôle du lien Bluetooth coupe la musique en cours. Le risque est réel pour les personnes ciblées (journalistes, diplomates, dirigeants). Pour elles, la seule précaution en attendant les mises à jour est de ne pas utiliser ces écouteurs dans des contextes sensibles. Pour les autres : installer le firmware de l'application du fabricant dès qu'il sort.

## Sources

- [Publication d'ERNW sur Insinuator](https://insinuator.net/2025/06/airoha-bluetooth-security-vulnerabilities/)
