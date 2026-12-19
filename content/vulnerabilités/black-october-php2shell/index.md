---
title: "« Black October » : PHP2Shell et une semaine de correctifs en urgence"
coverTitle: "PHP2Shell"
date: 2026-10-23
showHero: false
tags: ["PHP", "RCE", "CVE", "Linux", "Signal"]
summary: "Dans la semaine du 19 octobre 2026, surnommée « Black October », PHP corrige en urgence deux failles critiques, le ZDI expose apparemment par erreur des failles du noyau Linux et un CVE touche les appels Signal. Ce qui est confirmé, et ce qui relève du buzz."
authors:
  - "gabin"
---

Du 20 au 23 octobre 2026, trois alertes se succèdent sous le label « Black October ». Mercredi 21, PHP publie en urgence les versions 8.5.12, 8.4.27, 8.3.36 et 8.2.35 : deux failles critiques (CVE-2026-109618 et CVE-2026-109619, notées 9,2/10) permettent l'exécution de code à distance sans authentification. Dans la nuit du 21 au 22, le Zero Day Initiative (ZDI) de Trend Micro poste sur la liste publique du noyau des rapports de failles non corrigées, apparemment par erreur. Dès le 20, un CVE touche les appels de Signal.

![Chronologie des faits confirmés du 20 au 23 octobre 2026](chronologie.png)

## PHP2Shell : menace réelle, exploits fragiles

Wiz a démontré une exécution de code sans authentification sur WordPress, Drupal et Joomla et baptisé « php2shell » son exploit. Les failles touchent le cœur de PHP : gestion des erreurs de mémoire et état entre requêtes. php.net juge le risque maximal sur Apache mod_php : une requête y déclenche l'attaque avant tout code applicatif. Le SANS ISC passe en infocon jaune le 21, puis au vert le 23, jugeant qu'aucun exploit fiable n'est public et que les preuves de concept, souvent générées par IA, exigent des configurations particulières. Seule la mise à jour protège, rappelle php.net.

## Une fuite de rapports, un bug d'appel

Côté noyau, les rapports du ZDI détaillent des bugs sans correctif, dont deux failles KSMBD notées 9,0 ; le mainteneur Greg Kroah-Hartman demande pourquoi ils sont publics. Côté Signal, le CVE-2026-113380 (9,3/10) permet à un correspondant de saturer la file d'événements d'un appel pour bloquer le raccrochage : l'audio, peut-être la vidéo, continue. Corrigé dans RingRTC 2.72.0 début septembre, il n'est publié que le 20 octobre.

## Ce qu'il faut faire

- Mettre à jour PHP vers **8.5.12, 8.4.27, 8.3.36 ou 8.2.35** (ou les paquets de sa distribution) ; PHP 8.1 et antérieur n'est plus supporté.
- En attendant, garder `session.upload_progress.enabled=0` jusqu'à la prochaine mise à jour (php.net).
- Mettre à jour Signal pour embarquer RingRTC 2.72.0 ou plus récent.
- Côté noyau, suivre les correctifs des mainteneurs.

« Black October » mélange alertes réelles et affirmations non confirmées, comme une exploitation massive aboutie : au 23 octobre, rien de tel n'est établi. La semaine montre une divulgation coordonnée qui a fonctionné, et la course aux correctifs qu'elle impose.

## Sources

- [Avis de sécurité php.net du 21 octobre 2026](https://www.php.net/archive/2026.php)
- [NVD : CVE-2026-109618](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) et [CVE-2026-109619](https://nvd.nist.gov/vuln/detail/CVE-2026-109619)
- [PHP Foundation : la release de sécurité du 21 octobre](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/)
- [Wiz Research : PHP2Shell](https://www.wiz.io/blog/php2shell-php-rce)
- [Alerte de la CISA](https://www.cisa.gov/news-events/alerts/2026/10/21/critical-vulnerabilities-php-require-immediate-patching)
- SANS ISC : [infocon jaune, 21 oct.](https://isc.sans.edu/diary/33440), [analyse des exploits, 23 oct.](https://isc.sans.edu/diary/33452), [bilan, 23 oct.](https://isc.sans.edu/diary/33450)
- [Phoronix : rapports ZDI postés sur la liste publique du noyau](https://www.phoronix.com/news/LKML-New-Trend-Vulnerabilities)
- [GitHub Advisory Database : GHSA-5c63-xm6f-r368 (Signal / RingRTC)](https://github.com/advisories/GHSA-5c63-xm6f-r368)
- [NVD : CVE-2026-113380](https://nvd.nist.gov/vuln/detail/CVE-2026-113380)
