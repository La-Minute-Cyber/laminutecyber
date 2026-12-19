---
title: "Opération Aurora : en janvier 2010, Google révèle une attaque « originaire de Chine »"
coverTitle: "Opération Aurora"
coverKicker: "Google · 12 janvier 2010"
date: 2026-02-02
showHero: false
tags: ["Opération Aurora", "Google", "Chine", "APT", "Internet Explorer", "Histoire"]
summary: "Le 12 janvier 2010, Google révèle une intrusion « très sophistiquée et ciblée » dans son infrastructure, « originaire de Chine » : propriété intellectuelle volée, au moins vingt autres entreprises touchées, comptes Gmail de militants visés. L'épisode fait entrer le terme « APT » dans le discours public."
authors:
  - "gabin"
---

Le 12 janvier 2010, Google révèle dans un billet que mi-décembre, une intrusion « très sophistiquée et ciblée », « originaire de Chine », a dérobé de la propriété intellectuelle dans son infrastructure d'entreprise. Au moins vingt autres grandes entreprises — Internet, finance, technologie, médias, chimie — ont été ciblées de la même manière. Google pense que les attaquants visaient surtout les comptes Gmail de militants chinois des droits de l'homme : deux comptes ont été consultés (date de création, lignes d'objet), pas le contenu des e-mails — un objectif que Google estime non atteint.

![Premiers paragraphes du billet de Google du 12 janvier 2010](billet-google.png)
*Les [premiers paragraphes du billet](https://googleblog.blogspot.com/2010/01/new-approach-to-china.html) signé David Drummond, directeur juridique de Google.*

## Un zéro-day d'Internet Explorer

Deux jours plus tard, Microsoft confirme qu'Internet Explorer a été l'un des vecteurs de ces attaques « ciblées et limitées », qui visaient alors IE 6. La faille, CVE-2010-0249, est un défaut de gestion mémoire (use-after-free) qui touche IE 6 à 8 ; Microsoft publie un correctif hors bande le 21 janvier (MS10-002). Le 14 janvier, McAfee baptise l'opération « Aurora » : ce mot figurait dans le chemin de fichier inscrit dans deux binaires malveillants — vraisemblablement le nom interne de la campagne.

## De Google.cn à Hong Kong

Dans le même billet, Google annonce qu'il ne censurera plus Google.cn, lancé en janvier 2006 en acceptant de censurer des résultats. Le 21 janvier, dans un discours sur la liberté d'Internet, Hillary Clinton appelle les autorités chinoises à mener une enquête approfondie et « transparente » sur ces intrusions. Le 22 mars, Google cesse de censurer et redirige les visiteurs de Google.cn vers Google.com.hk, non censuré et servi depuis Hong Kong.

![Chronologie de l'opération Aurora, de décembre 2009 à février 2013](chronologie.png)

## La naissance du discours « APT »

Dès le 14 janvier 2010, McAfee classe ces attaques parmi les « advanced persistent threats » (APT), un terme alors surtout employé par les gouvernements. Mandiant livre ses premiers détails sur les APT dès son rapport M-Trends de janvier 2010, puis, en février 2013, son rapport APT1, qui relie le groupe le plus prolifique à l'unité 61398 de l'Armée populaire de libération (141 organisations, 20 secteurs, depuis 2006). Google, lui, n'a jamais nommé le gouvernement chinois : il parle d'une attaque « originaire de Chine ». L'attribution à l'État chinois reste le fait de chercheurs, pas une confirmation officielle.

## Sources

- [Billet de Google, « A new approach to China » (12 janvier 2010)](https://googleblog.blogspot.com/2010/01/new-approach-to-china.html)
- [Blog MSRC : avis de sécurité 979352 (14 janvier 2010)](https://www.microsoft.com/en-us/msrc/blog/2010/01/security-advisory-979352-released)
- [Billet de George Kurtz, McAfee (14 janvier 2010, via archive.org)](https://web.archive.org/web/20120117224754/http://siblog.mcafee.com/cto/operation-%E2%80%9Caurora%E2%80%9D-hit-google-others/)
- [Bulletin MS10-002 (21 janvier 2010)](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-002) et [billet MSRC associé](https://www.microsoft.com/en-us/msrc/blog/2010/01/bulletin-ms10-002-released)
- [Fiche NVD de CVE-2010-0249](https://nvd.nist.gov/vuln/detail/CVE-2010-0249)
- [Discours de Hillary Clinton sur la liberté d'Internet (21 janvier 2010)](https://2009-2017.state.gov/secretary/20092013clinton/rm/2010/01/135519.htm)
- [Billet de Google, « A new approach to China: an update » (22 mars 2010)](https://googleblog.blogspot.com/2010/03/new-approach-to-china-update.html)
- [Rapport Mandiant APT1 (février 2013)](https://services.google.com/fh/files/misc/mandiant-apt1-report.pdf)
