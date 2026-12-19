---
title: "NotPetya : le faux rançongiciel du 27 juin 2017"
coverTitle: "NotPetya"
coverKicker: "27 juin 2017"
date: 2026-06-27
showHero: false
tags: ["NotPetya", "Wiper", "Rançongiciel", "Ukraine", "Supply chain", "Histoire"]
summary: "Le 27 juin 2017, une attaque partie d'Ukraine se propage dans le monde entier en réclamant 300 $ en bitcoins. C'est un effaceur de disques déguisé en rançongiciel : payer ne déchiffre rien. Des milliards de dollars de dégâts, une attaque attribuée à l'armée russe."
authors:
  - "gabin"
---

Le 27 juin 2017, une cyberattaque frappe l'Ukraine puis s'étend à plusieurs pays le jour même. Elle se présente comme un rançongiciel — fichiers chiffrés, 300 $ réclamés en bitcoins —, mais c'est un effaceur de disques : payer ne déchiffre rien.

![La chaîne de l'attaque NotPetya, de la mise à jour piégée à la fausse rançon](propagation.png)

## Une mise à jour piégée

Le point d'entrée est M.E.Doc, un logiciel de comptabilité fiscale largement utilisé par les comptables ukrainiens. Son mécanisme de mise à jour, compromis via une porte dérobée dans l'environnement de développement dès le 14 avril 2017, exécute la charge malveillante le 27 juin vers 10 h 30 GMT, observe Microsoft via le processus EzVit.exe.

## Un rançongiciel qui n'en est pas un

Le malware vole des identifiants Windows (outil dérivé de Mimikatz), se déplace avec PsExec et WMI, et exploite EternalBlue et EternalRomance, deux failles corrigées par MS17-010 le 14 mars 2017. Il chiffre les fichiers et, avec les droits administrateur, le MBR, derrière un faux CHKDSK, puis réclame 300 $. Mais l'identifiant d'installation affiché est aléatoire (Kaspersky) : aucune clé ne peut en être déduite, confirme la CISA. Posteo bloque l'e-mail de contact dès le midi du 27 juin.

## Des milliards de dégâts, une attribution russe

Maersk estime l'impact à 200-300 millions de dollars, FedEx à 300 millions (TNT Express), Merck à 135 millions de ventes en moins et 175 millions de dépenses au troisième trimestre 2017. Le 15 février 2018, la Maison Blanche la qualifie d'attaque la plus destructrice et la plus coûteuse de l'histoire et l'attribue à l'armée russe ; le gouvernement britannique fait de même. En octobre 2020, six officiers du GRU (unité 74455) sont inculpés aux États-Unis pour des attaques incluant NotPetya.

![Extrait de la déclaration de la Maison Blanche du 15 février 2018](maison-blanche.png)
*La [déclaration de la Maison Blanche](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/) du 15 février 2018, qui attribue l'attaque à l'armée russe.*

## Ce que ça montre

Le correctif MS17-010 existait depuis trois mois et demi, et WannaCry avait exploité EternalBlue un mois et demi plus tôt. Maersk le constate : contre ce malware inédit, correctifs et antivirus n'ont pas suffi, l'attaque entrant par une mise à jour légitime. D'où les leçons habituelles — patcher vite, segmenter, sauvegarder hors ligne — et la méfiance envers les mises à jour des logiciels métier.

## Sources

- [Alerte CISA TA17-181A « Petya Ransomware » et rapport d'analyse MIFR-10130295](https://www.cisa.gov/news-events/alerts/2017/07/01/petya-ransomware)
- [Microsoft Security Blog, « New ransomware, old techniques: Petya adds worm capabilities », 27 juin 2017](https://www.microsoft.com/en-us/security/blog/2017/06/27/new-ransomware-old-techniques-petya/)
- [ESET, « TeleBots are back: supply-chain attacks against Ukraine », 30 juin 2017](https://www.welivesecurity.com/2017/06/30/telebots-back-supply-chain-attacks-against-ukraine/)
- [Kaspersky Securelist, « ExPetr/Petya/NotPetya is a Wiper, Not Ransomware », 28 juin 2017](https://securelist.com/expetrpetyanotpetya-is-a-wiper-not-ransomware/78902/)
- [Posteo, « Update: Petya aimed at destroying data », 27 juin 2017](https://posteo.de/en/blog/update-petya-aimed-at-destroying-data)
- [Déclaration de la Maison Blanche, 15 février 2018](https://trumpwhitehouse.archives.gov/briefings-statements/statement-press-secretary-25/) et [communiqué du gouvernement britannique](https://www.gov.uk/government/news/foreign-office-minister-condemns-russia-for-notpetya-attacks)
- [Département de la Justice US, inculpation de six officiers du GRU, octobre 2020](https://www.justice.gov/archives/opa/pr/six-russian-gru-officers-charged-connection-worldwide-deployment-destructive-malware-and)
- [Rapport semestriel T2 2017 de Maersk](https://investor.maersk.com/static-files/7eee21c8-e825-46d2-bc62-dcd155d00e88), [10-Q de FedEx (T1 2018)](https://www.sec.gov/Archives/edgar/data/1048911/000156459017018835/fdx-10q_20170831.htm) et [10-Q de Merck (T3 2017)](https://www.sec.gov/Archives/edgar/data/310158/000031015817000045/mrk0930201710q.htm)
- [Alerte CISA TA17-132A sur WannaCry](https://www.cisa.gov/news-events/alerts/2017/05/12/indicators-associated-wannacry-ransomware)
