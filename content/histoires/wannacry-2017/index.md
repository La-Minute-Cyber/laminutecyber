---
title: "WannaCry, 12 mai 2017 : propagé par un exploit dérobé à la NSA, stoppé par un nom de domaine"
coverTitle: "Le ver WannaCry"
coverKicker: "12 mai 2017"
date: 2026-05-12
showHero: false
tags: ["Rançongiciel", "WannaCry", "EternalBlue", "Ver", "Histoire", "MS17-010"]
summary: "Le 12 mai 2017, le rançongiciel WannaCry se propage tout seul grâce à EternalBlue, un exploit dérobé à la NSA qui cible une faille Windows. Plus de 200 000 machines sont touchées ; un chercheur arrête la propagation de cette variante en enregistrant un nom de domaine."
authors:
  - "gabin"
---

Le vendredi 12 mai 2017, un rançongiciel baptisé WannaCry se répand dès le matin sur les réseaux du monde entier. Il chiffre les fichiers des machines touchées et demande une rançon d'environ 300 dollars en bitcoins. Plus de 200 000 ordinateurs dans au moins 100 pays sont affectés, selon le National Audit Office britannique. Au Royaume-Uni, le NHS déclare un incident majeur à 16 h.

## Un exploit dérobé à la NSA

WannaCry n'a besoin d'aucun clic : c'est un ver. Il exploite EternalBlue, un code qui cible une faille du service de partage de fichiers Windows (SMBv1). Microsoft avait corrigé cette faille le 14 mars 2017 (bulletin MS17-010), mais de nombreuses machines n'étaient pas à jour. Les Shadow Brokers l'avaient publié le 14 avril 2017 après l'avoir dérobé à la NSA, selon Brad Smith, président de Microsoft.

![Mécanisme de propagation de WannaCry et de son kill switch](propagation.png)

## Le nom de domaine qui arrête tout

Avant de chiffrer, le ver tente de joindre un domaine au nom absurde, codé en dur dans son programme : `iuqerfsodp9ifjaposdfjhgosurijfaewrwergwea.com`. Si la connexion réussit, il s'arrête sans infecter la machine ; si elle échoue, il passe à l'attaque, décrit l'alerte de la CISA. Dans l'après-midi du 12 mai, un chercheur qui signe MalwareTech enregistre ce domaine pour suivre la propagation : du même coup, il bloque les nouvelles infections de cette variante. Le CERT-FR signale que d'autres variantes ont pu être distribuées ; l'enregistrement du domaine ne bloquait que la variante initiale.

![Paragraphe « Dropper » de l'alerte CISA décrivant le domaine du kill switch](cisa-kill-switch.png)
*La section « Dropper » de l'[alerte TA17-132A de la CISA](https://www.cisa.gov/news-events/alerts/2017/05/12/indicators-associated-wannacry-ransomware), mise à jour après l'attribution de l'attaque à la Corée du Nord.*

## Des dégâts considérables

Au Royaume-Uni, au moins 80 des 236 trusts du NHS sont touchés et 595 cabinets de médecins généralistes infectés ; NHS England estime à plus de 19 000 les rendez-vous annulés. Aucune organisation du NHS n'a payé la rançon, relève le National Audit Office. En décembre 2017, les États-Unis attribuent publiquement l'attaque à la Corée du Nord, rejoints par cinq pays alliés.

Un mois et demi plus tard, fin juin 2017, NotPetya réutilise le même EternalBlue. En février 2018, la Maison-Blanche l'attribue à l'armée russe et la qualifie de « cyber-attaque la plus destructive et coûteuse de l'histoire ». Dans les deux cas, le correctif existait depuis des mois : la leçon de WannaCry tient en une mise à jour.

## Sources

- [Alerte TA17-132A de la CISA (US-CERT), 12 mai 2017](https://www.cisa.gov/news-events/alerts/2017/05/12/indicators-associated-wannacry-ransomware)
- [Microsoft Security Blog : « WannaCrypt ransomware worm targets out-of-date systems », 12 mai 2017](https://www.microsoft.com/en-us/security/blog/2017/05/12/wannacrypt-ransomware-worm-targets-out-of-date-systems/)
- [Brad Smith (Microsoft) : « The need for urgent collective action… », 14 mai 2017](https://blogs.microsoft.com/on-the-issues/2017/05/14/need-urgent-collective-action-keep-people-safe-online-lessons-last-weeks-cyberattack/)
- [MalwareTech : « How to Accidentally Stop a Global Cyber Attacks », 13 mai 2017](https://www.malwaretech.com/2017/05/how-to-accidentally-stop-a-global-cyber-attacks.html)
- [Alerte CERTFR-2017-ALE-010 du CERT-FR, 12 mai 2017](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2017-ALE-010/)
- [Bulletin CERTFR-2017-ACT-016 du CERT-FR (fuite Shadow Brokers), 18 avril 2017](https://www.cert.ssi.gouv.fr/actualite/CERTFR-2017-ACT-016/)
- [National Audit Office : « Investigation: WannaCry cyber attack and the NHS », octobre 2017](https://www.nao.org.uk/wp-content/uploads/2017/10/Investigation-WannaCry-cyber-attack-and-the-NHS.pdf)
- [Maison-Blanche : briefing sur l'attribution de WannaCry à la Corée du Nord, 19 décembre 2017](https://trumpwhitehouse.archives.gov/briefings-statements/press-briefing-on-the-attribution-of-the-wannacry-malware-attack-to-north-korea-121917/)
- [Microsoft Security Blog : NotPetya réutilise EternalBlue, 27 juin 2017](https://www.microsoft.com/en-us/security/blog/2017/06/27/new-ransomware-old-techniques-petya-adds-worm-capabilities/)
- [Maison-Blanche : déclaration sur NotPetya, 15 février 2018](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/)
