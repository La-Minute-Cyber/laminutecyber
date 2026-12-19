---
title: "MongoBleed : une faille de MongoDB expose la mémoire des serveurs sans authentification"
coverTitle: "Fuite MongoBleed"
coverKicker: "CVE-2025-14847"
date: 2025-12-19
showHero: false
tags: ["MongoDB", "CVE", "Fuite de mémoire", "CERT-FR", "CISA"]
summary: "CVE-2025-14847, surnommée MongoBleed, permet à un attaquant non authentifié de lire des fragments de la mémoire d'un serveur MongoDB. Les correctifs sont sortis le 19 décembre, et la faille est déjà exploitée."
authors:
  - "gabin"
---

Le 19 décembre, MongoDB a corrigé CVE-2025-14847, surnommée « MongoBleed » : une faille qui permet à un attaquant non authentifié de lire des données en mémoire sur un serveur. Notée 8,7 sur 10 (CVSS 4.0), elle touche les branches de MongoDB Server de la 3.6 à la 8.2. Dix jours plus tard, la CISA l'ajoutait à son catalogue des vulnérabilités exploitées.

![Comment MongoBleed lit la mémoire d'un serveur](mechanism.png)

## Un message compressé à la taille gonflée

La faille se trouve dans la décompression zlib des messages réseau. L'attaquant envoie un message qui annonce une taille décompressée bien plus grande que son contenu réel : le serveur alloue un buffer de cette taille et n'y décompresse que le petit message, mais à cause du bug il traite tout le buffer comme des données valides. Le parsing BSON lit alors des « noms de champs » dans la mémoire non initialisée. En répétant les sondes, l'attaquant agrège des fragments : journaux internes, secrets, données système. Le chercheur Joe DeSimone a publié un code d'exploitation public, baptisé « MongoBleed ».

![Bulletin du CERT-FR du 29 décembre 2025](cert-fr.png)
*La [section consacrée à CVE-2025-14847](https://www.cert.ssi.gouv.fr/actualite/CERTFR-2025-ACT-057/) dans le bulletin d'actualité du CERT-FR.*

## Le parallèle avec Heartbleed

D'où le parallèle avec Heartbleed (CVE-2014-0160) : en avril 2014, un bug de l'extension Heartbeat d'OpenSSL permettait déjà de lire des informations sensibles en mémoire, à distance. Comme Heartbleed, MongoBleed ne demande aucun identifiant ; à la différence, il faut multiplier les requêtes pour récupérer de larges zones mémoire. Le CERT-FR invite à repérer ce schéma dans les journaux : plusieurs milliers de connexions par minute.

## Ce qu'il faut faire

- Mettre à jour vers **8.2.3, 8.0.17, 7.0.28, 6.0.27, 5.0.32 ou 4.4.30**. Les branches 4.2, 4.0 et 3.6 sont également affectées, sans correctif listé par l'éditeur.
- En attendant, désactiver la compression zlib (`net.compression.compressors` sans `zlib`), le contournement proposé par MongoDB.
- Surveiller les journaux et changer les secrets qui ont pu transiter en mémoire.

Selon Censys, cité par BleepingComputer, plus de 87 000 instances MongoDB potentiellement vulnérables étaient exposées sur Internet au 27 décembre. La CISA donne jusqu'au 19 janvier 2026 aux agences fédérales américaines pour appliquer les correctifs.

## Sources

- [Avis MongoDB SERVER-115508](https://jira.mongodb.org/browse/SERVER-115508)
- [Fiche CVE-2025-14847 (NVD)](https://nvd.nist.gov/vuln/detail/CVE-2025-14847)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [CERT-FR CERTFR-2025-AVI-1134](https://www.cert.ssi.gouv.fr/avis/CERTFR-2025-AVI-1134/) et [bulletin CERTFR-2025-ACT-057](https://www.cert.ssi.gouv.fr/actualite/CERTFR-2025-ACT-057/)
- [OX Security : analyse du correctif](https://www.ox.security/blog/attackers-could-exploit-zlib-to-exfiltrate-data-cve-2025-14847/) et [décryptage de l'exploit](https://www.ox.security/blog/poc-exploiting-mongobleed-cve-2025-14847-technical-walkthrough/)
- [Preuve de concept de Joe DeSimone](https://github.com/joe-desimone/mongobleed)
- [BleepingComputer : chiffres Censys](https://www.bleepingcomputer.com/news/security/exploited-mongobleed-flaw-leaks-mongodb-secrets-87k-servers-exposed/)
- [Fiche CVE-2014-0160, Heartbleed (NVD)](https://nvd.nist.gov/vuln/detail/CVE-2014-0160)
