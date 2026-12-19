---
title: "Log4Shell, quatre ans après : 13 % des téléchargements de Log4j contenaient encore la faille en 2025"
coverTitle: "Log4Shell, quatre ans"
coverKicker: "CVE-2021-44228"
date: 2025-12-10
showHero: False
tags: ["Log4j", "Log4Shell", "CVE-2021-44228", "Supply chain", "Dépendances"]
summary: "Divulguée le 9 décembre 2021, la faille Log4Shell (CVE-2021-44228), notée 10 sur 10, a déclenché dix jours de correctifs en urgence. Quatre ans après, environ 13 % des téléchargements de Log4j contenaient encore une version vulnérable, selon Sonatype."
authors:
  - "gabin"
---

Le 9 décembre 2021, la faille Log4Shell est divulguée : dans Apache Log4j, une bibliothèque de journalisation Java, un simple message journalisé peut suffire à exécuter du code à distance. Signalée par Chen Zhaojun (Alibaba Cloud), CVE-2021-44228 est notée 10 sur 10 (CVSS) et touche les versions 2.0-beta9 à 2.14.1 de log4j-core. Apache publie le correctif 2.15.0 le jour même.

Le mécanisme : les fonctions JNDI de Log4j résolvent des références insérées dans les messages de log. Un attaquant glisse une adresse LDAP dans un champ journalisé, un en-tête User-Agent par exemple, et le serveur charge le code désigné.

![Chronologie des correctifs d'Apache Log4j en décembre 2021](chronologie.png)

## Dix jours de correctifs en urgence

Le correctif 2.15.0 se révèle incomplet dans certaines configurations : deux autres failles suivent en une semaine, CVE-2021-45046 puis CVE-2021-45105. Google compte alors 35 863 artefacts de Maven Central dépendant du code affecté, soit plus de 8 % du dépôt, contre 2 % en moyenne pour un avis de sécurité.

![Extrait de l'alerte CERTFR-2021-ALE-022 du CERT-FR](alerte-certfr.png)
*L'[alerte du CERT-FR](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2021-ALE-022/) du 10 décembre 2021 : une attaque réalisable sans authentification, déjà activement exploitée.*

## Une faille « endémique »

En juillet 2022, le Cyber Safety Review Board américain qualifie Log4j de « vulnérabilité endémique » : des versions non corrigées resteront dans les systèmes « peut-être une décennie ou plus ». Fin 2023, Veracode mesure que 38 % des applications utilisant Log4j ont une version vulnérable, dont 32 % sur la branche 1.2.x, en fin de vie depuis 2015. En 2025, Sonatype a compté près de 300 millions de téléchargements de Log4j, dont environ 13 % — 40 millions — contenaient encore Log4Shell.

## Ce qu'il faut faire

Inventorier ses dépendances, y compris transitives : ce manque de visibilité a rendu le correctif si difficile en 2021, et le CSRB recommande d'améliorer l'outillage des SBOM, ces inventaires de composants logiciels. Concrètement : mettre à jour Log4j vers une version corrigeant tous les CVE de décembre 2021, et sortir de Log4j 1.x.

Le problème dépasse Java : en septembre 2025, le ver Shai-Hulud volait des jetons npm pour republier les paquets de ses victimes. Dans les deux cas, tout commence par le même réflexe : savoir ce que l'on a installé.

## Sources

- [Page sécurité d'Apache Logging Services (CVE-2021-44228, 45046, 45105)](https://logging.apache.org/security.html)
- [NVD : CVE-2021-44228](https://nvd.nist.gov/vuln/detail/CVE-2021-44228)
- [Avis conjoint CISA, FBI, NSA et partenaires (AA21-356A)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-356a)
- [Alerte CERTFR-2021-ALE-022 du CERT-FR](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2021-ALE-022/)
- [Directive d'urgence ED 22-02 de la CISA, 17 décembre 2021](https://www.cisa.gov/news-events/alerts/2021/12/17/cisa-issues-ed-22-02-directing-federal-agencies-mitigate-apache-log4j-vulnerabilities)
- [Google Open Source Insights : impact sur Maven Central, 17 décembre 2021](https://security.googleblog.com/2021/12/understanding-impact-of-apache-log4j.html)
- [Rapport du Cyber Safety Review Board, 11 juillet 2022](https://www.cisa.gov/sites/default/files/publications/CSRB-Report-on-Log4-July-11-2022_508.pdf)
- [Veracode : l'état de Log4j deux ans après, 7 décembre 2023](https://www.veracode.com/blog/state-of-log4j-vulnerabilities-how-much-did-log4shell-change/)
- [Sonatype : les téléchargements de Log4j en 2025, 10 décembre 2025](https://www.sonatype.com/blog/unnecessary-risk-the-persistence-of-open-source-vulnerabilities)
- [Maven Central : dates de publication des versions de log4j-core](https://repo1.maven.org/maven2/org/apache/logging/log4j/log4j-core/)
