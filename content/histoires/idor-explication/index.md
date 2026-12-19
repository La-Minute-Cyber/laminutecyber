---
title: "Qu'est-ce qu'une IDOR ? La faille « bête » derrière l'ANTS"
coverTitle: "La faille IDOR"
coverKicker: "ANTS · avril 2026"
date: 2026-05-25
showHero: False
tags: ["IDOR", "ANTS", "OWASP", "Contrôle d'accès", "Fuite de données"]
summary: "En avril 2026, les données de 11,7 millions de comptes du portail de l'ANTS seraient exposées. Plusieurs experts évoquent une faille IDOR : un défaut de contrôle d'accès si simple qu'il suffit de changer un numéro dans une requête."
authors:
  - "gabin"
---

Le 15 avril 2026, l'Agence nationale des titres sécurisés (ANTS) détecte un incident sur ants.gouv.fr, le portail des cartes d'identité, passeports et permis de conduire. Elle ne communique que cinq jours plus tard, puis chiffre dans son point d'étape du 21 avril : 11,7 millions de comptes seraient concernés. Le mécanisme exact n'est pas confirmé, mais plusieurs experts cités par la presse évoquent une faille IDOR, qualifiée de « vraiment stupide » par l'attaquant lui-même, rapporte Numerama.

## Le principe : changer un numéro

IDOR signifie Insecure Direct Object Reference, « référence directe non sécurisée à un objet ». Connecté avec son propre compte, l'attaquant modifie un identifiant dans une requête — /compte?id=1042 devient /compte?id=1043 — et le serveur renvoie les données du compte voisin sans vérifier qu'il a le droit de les voir, comme le décrit le CWE-639 du MITRE. Répétée par un script, la manipulation aspire les fiches les unes après les autres.

![Le mécanisme d'une IDOR, en quatre étapes](idor-mecanisme.png)

## Une faille vieille comme le web

Le terme IDOR est popularisé par le Top 10 OWASP de 2007, où la faille occupait déjà la quatrième place. Elle figure aujourd'hui dans la catégorie « Broken Access Control », première du classement 2021 avec plus de 318 000 occurrences recensées par OWASP. Pour les API, on parle aussi de BOLA (Broken Object Level Authorization).

![Extrait du point d'étape de l'ANTS du 21 avril 2026](ants-point-etape.png)
*Le [point d'étape officiel de l'ANTS](https://ants.gouv.fr/toute-l-actualite/incident-de-securite-relatif-au-portail-antsgouvfr-point-detape-du-21-avril-2026) du 21 avril 2026 : « 11,7 millions de comptes seraient concernés ».*

## Ce qu'il faut faire

Côté développeurs, la parade est connue : vérifier côté serveur que l'utilisateur est bien propriétaire de la ressource demandée, refuser l'accès par défaut, limiter le débit des API et journaliser les échecs. Côté usagers, l'ANTS recommande de changer son mot de passe à la prochaine connexion et de se méfier des messages suspects : des données comme le nom, l'adresse ou la date de naissance permettent de crédibiliser un phishing, souligne un chercheur de Synacktiv cité par franceinfo.

Fin avril, un mineur de 15 ans a été interpellé, soupçonné d'être à l'origine de la fuite, selon le parquet de Paris (communiqué relayé par l'AFP). Le portail a été placé en maintenance le 24 avril au soir.

## Sources

- [ANTS : incident de sécurité relatif au portail ants.gouv.fr, 20 avril 2026](https://ants.gouv.fr/toute-l-actualite/incident-de-securite-relatif-au-portail-antsgouvfr)
- [ANTS : point d'étape du 21 avril 2026](https://ants.gouv.fr/toute-l-actualite/incident-de-securite-relatif-au-portail-antsgouvfr-point-detape-du-21-avril-2026)
- [ANTS : point d'étape du 24 avril 2026, fermeture du portail pour maintenance](https://ants.gouv.fr/toute-l-actualite/incident-de-securite-concernant-le-portail-antsgouvfr-point-detape-du-24-avril-2026-fermeture-du-portail-pour-maintenance)
- [OWASP Top 10 2021 : A01 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)
- [MITRE : CWE-639, Authorization Bypass Through User-Controlled Key](https://cwe.mitre.org/data/definitions/639.html)
- [PortSwigger Web Security Academy : Insecure direct object references (IDOR)](https://portswigger.net/web-security/access-control/idor)
- [OWASP Top 10 2010 (PDF), tableau de correspondance 2007-2010](https://wiki.owasp.org/images/4/44/OWASP_Top_10_-_2010.pdf)
- [Numerama : « Elle aurait provoqué la fuite de l'ANTS : c'est quoi, une faille IDOR ? »](https://www.numerama.com/cyberguerre/2242883-elle-aurait-provoque-la-fuite-de-lants-cest-quoi-une-faille-idor.html)
- [franceinfo : « L'ANTS visée par une cyberattaque massive », 20 avril 2026](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/l-ants-visee-par-une-cyberattaque-massive-jusqu-a-10-millions-de-comptes-concernes_7952141.html)
- [RFI / AFP : un mineur de 15 ans soupçonné d'être le hackeur derrière la fuite, 30 avril 2026](https://www.rfi.fr/fr/france/20260430-france-un-mineur-de-15-ans-soup%C3%A7onn%C3%A9-d-%C3%AAtre-le-hackeur-derri%C3%A8re-la-fuite-massive-de-donn%C3%A9es-d-identit%C3%A9)
