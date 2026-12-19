---
title: "Frigos de supermarchés : une deuxième vague de cyberattaques touche l'Europe"
coverTitle: "Frigos piratés"
coverKicker: "Supermarchés · 2 novembre 2026"
date: 2026-11-04
showHero: False
tags: ["Cyberattaque", "Supermarchés", "Réfrigération", "Danfoss", "CERT-FR", "Europe"]
summary: "Dans la nuit du 1er au 2 novembre 2026, des contrôleurs de réfrigération de supermarchés ont été piratés dans au moins 14 pays européens, trois semaines après une première vague en France. Les attaquants ont forcé les frigos en mode dégivrage ; la piste russe est évoquée, sans attribution officielle."
authors:
    - "gabin"
---

Dans la nuit du 1er au 2 novembre, une deuxième vague de cyberattaques a frappé les systèmes de réfrigération de supermarchés dans au moins 14 pays européens, selon Le Grand Continent. Plus de 100 magasins ont vu leurs frigos chauffer, jusqu'à 50 °C en Suède, trois semaines après une première vague ayant touché environ 700 supermarchés français selon le gouvernement. Même mécanisme : les évaporateurs ont été forcés à distance en mode dégivrage, détruisant des denrées.

La Belgique est parmi les plus touchés : plusieurs dizaines de magasins Delhaize, une quinzaine de Carrefour, et une enquête du parquet fédéral. L'Irlande compte 13 supermarchés SuperValu touchés. Le 2 novembre, des chambres froides de l'Établissement français du sang ont aussi été visées via leur prestataire frigorifique, sans impact sanitaire selon l'EFS.

![Chronologie des deux vagues d'attaques](chronologie.png)

## Des contrôleurs exposés sur Internet

La cause racine est la même qu'en octobre : des interfaces de gestion accessibles depuis Internet, parfois avec les identifiants d'usine par défaut, sur des équipements en fin de vie sans correctif. Le CERT-FR avait publié le 12 octobre l'alerte CERTFR-2026-ALE-012 sur les contrôleurs Danfoss (séries AK-SM et AK-SC), étendue le 13 aux systèmes Copeland et Dixell XWEB. Danfoss précise que la plupart des unités piratées sont d'anciens modèles qu'il ne met plus à jour.

![Extrait de l'alerte du CERT-FR](cert-fr.png)
*L'[alerte CERTFR-2026-ALE-012](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/) du CERT-FR, capturée dans sa version du 20 octobre 2026 (la page a été modifiée depuis).*

## Une piste russe, sans attribution

Aucune rançon n'a été demandée, aucun groupe n'a été officiellement identifié. Selon Forescout (cité par Le Grand Continent), la plupart des quelque vingt attaques revendiquées cette année contre des systèmes de réfrigération l'ont été par des groupes prorusses. Entre le 20 et le 30 octobre, Lupovis a observé des tentatives de connexion contre ses leurres Danfoss avec les identifiants par défaut, depuis des serveurs déjà utilisés par des acteurs russes, sans preuve publique à ce stade.

## Ce qu'il faut faire

Le CERT-FR recommande aux exploitants de sortir les interfaces de gestion d'Internet, de n'y accéder que via VPN, de mettre à jour les firmwares et de changer les mots de passe par défaut. Selon Censys (cité par SecurityWeek), un peu plus de 1 000 interfaces Danfoss restaient exposées dans le monde, dont 220 en France contre 1 825 avant les attaques d'octobre.

## Sources

- [Alerte CERTFR-2026-ALE-012 du CERT-FR](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/) (12 octobre 2026, mise à jour le 13)
- [Le Grand Continent : au moins 15 pays européens touchés depuis le 11 octobre](https://legrandcontinent.eu/fr/2026/11/04/au-moins-15-pays-europeens-ont-ete-touches-par-les-cyberattaques-visant-les-refrigerateurs-de-supermarches/) (4 novembre 2026)
- [Help Net Security : deuxième vague de cyberattaques contre les supermarchés européens](https://www.helpnetsecurity.com/2026/11/02/european-supermarkets-refrigeration-units-cyberattacks/) (2 novembre 2026)
- [SecurityWeek : plus de 100 magasins européens touchés](https://www.securityweek.com/over-100-european-stores-hit-as-supermarket-fridge-attacks-resume/) (2 novembre 2026)
- [Al Jazeera / Reuters : qui attaque les congélateurs des supermarchés européens ?](https://www.aljazeera.com/news/2026/11/3/very-cold-war-whos-attacking-europes-supermarket-freezers) (3 novembre 2026)
- [Claroty Team82 : vulnérabilités des contrôleurs de réfrigération Danfoss](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)
