---
title: "Heartbleed, douze ans après : la faille OpenSSL qui lisait la mémoire des serveurs"
coverTitle: "Heartbleed, 12 ans"
coverKicker: "CVE-2014-0160"
date: 2026-04-13
showHero: False
tags: ["OpenSSL", "Heartbleed", "CVE-2014-0160", "TLS", "Histoire"]
summary: "Divulguée le 7 avril 2014, la faille Heartbleed (CVE-2014-0160) permettait de lire jusqu'à 64 Ko de la mémoire d'un serveur OpenSSL, sans laisser de trace. Douze ans plus tard, elle figure toujours au catalogue des vulnérabilités exploitées connues de la CISA."
authors:
  - "gabin"
---

Le 7 avril 2014, OpenSSL divulgue CVE-2014-0160 : dans les versions 1.0.1 à 1.0.1f, ainsi que la bêta 1.0.2, un contrôle de bornes manquant dans l'extension « heartbeat » de TLS permet de lire jusqu'à 64 Ko de la mémoire d'un correspondant. Le correctif 1.0.1g paraît le jour même. Présente depuis mars 2012, la faille a été découverte indépendamment par Neel Mehta (Google Security) et une équipe de Codenomicon, à l'origine du site heartbleed.com.

![Schéma en quatre étapes : requête heartbeat à la longueur mensongère, contrôle absent, fuite de 64 Ko de mémoire, répétition sans trace](heartbleed-mecanisme.png)

## Une fuite de mémoire sans trace

L'extension heartbeat (RFC 6520) sert à garder une connexion TLS active sans renégocier. Sa requête porte un champ « longueur » de deux octets, cru sans vérification : en annonçant 64 Ko sans envoyer autant de données, l'attaquant récupère jusqu'à 64 Ko de mémoire du serveur — clés privées, mots de passe, cookies de session. Répétable sur la même connexion, l'opération ne laisse aucune trace dans les journaux.

## Une clé privée volée en quelques heures

Dans la nuit du 8 avril, un scan d'Errata Security trouve 615 268 machines vulnérables sur 28,6 millions répondant en SSL. Le 11 avril, Cloudflare défie la communauté de voler la clé privée d'un serveur vulnérable : la clé est extraite le jour même, après au moins 2,5 millions de requêtes. Le 14 avril, l'Agence du revenu du Canada annonce que des pirates ont exploité Heartbleed : les données d'environ 900 contribuables sont compromises, selon le Commissariat à la vie privée du Canada. Le CERT-FR avait alerté dès le 8 avril.

![Extrait de l'alerte du CERT-FR : systèmes affectés et résumé](alerte-certfr.png)
*L'alerte [CERTFR-2014-ALE-003](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2014-ALE-003/) du CERT-FR, publiée le 8 avril 2014.*

## Douze ans après, toujours au catalogue

Le 29 mai 2014, la Linux Foundation annonce les premiers projets soutenus par sa Core Infrastructure Initiative : OpenSSL, OpenSSH et NTP, avec un audit d'OpenSSL confié à l'Open Crypto Audit Project. Ces efforts sont repris en 2020 au sein de l'Open Source Security Foundation (OpenSSF). Le NVD note la faille à 7,5 sur 10 ; la CISA l'a ajoutée le 4 mai 2022 à son catalogue KEV des vulnérabilités exploitées, où elle figure toujours.

La leçon n'a pas changé : savoir quelles versions d'OpenSSL tournent encore, serveurs et appliances comprises, et régénérer les clés exposées. Douze ans après, la même question se pose pour chaque faille d'une bibliothèque largement déployée, Log4Shell comprise.

## Sources

- [Avis de sécurité OpenSSL du 7 avril 2014 (CVE-2014-0160)](https://openssl-library.org/news/secadv/20140407.txt)
- [heartbleed.com, le site de Codenomicon](https://www.heartbleed.com/)
- [RFC 6520 : extension heartbeat pour TLS et DTLS](https://www.rfc-editor.org/rfc/rfc6520.txt)
- [Alerte CERT-FR CERTFR-2014-ALE-003, 8 avril 2014](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2014-ALE-003/)
- [Alerte CISA TA14-098A, 8 avril 2014](https://www.cisa.gov/news-events/alerts/2014/04/08/openssl-heartbleed-vulnerability-cve-2014-0160)
- [Errata Security, 9 avril 2014 : scan de l'Internet](https://blog.erratasec.com/2014/04/600000-servers-vulnerable-to-heartbleed.html)
- [Cloudflare, 11 avril 2014 : résultats du défi Heartbleed](https://blog.cloudflare.com/the-results-of-the-cloudflare-challenge/)
- [Commissariat à la vie privée du Canada, 14 avril 2014](https://www.canada.ca/en/news/archive/2014/04/statement-from-interim-privacy-commissioner-canada-regarding-heartbleed.html)
- [Linux Foundation, 29 mai 2014 : premiers projets de la Core Infrastructure Initiative](https://www.linuxfoundation.org/press/press-release/the-linux-foundations-core-infrastructure-initiative-announces-new-backers-first-projects-to-receive-support-and-advisory-board-members)
- [OpenSSF, 3 août 2020 : formation de l'Open Source Security Foundation](https://openssf.org/press-release/2020/08/03/technology-and-enterprise-leaders-combine-efforts-to-improve-open-source-security/)
- [NVD, fiche CVE-2014-0160](https://nvd.nist.gov/vuln/detail/CVE-2014-0160)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
