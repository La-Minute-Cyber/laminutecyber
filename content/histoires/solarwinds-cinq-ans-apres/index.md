---
title: "SolarWinds, cinq ans après : ce que SUNBURST a changé"
coverTitle: "SolarWinds et SUNBURST"
coverKicker: "Supply chain · 13 décembre 2020"
date: 2025-12-15
showHero: False
tags: ["SolarWinds", "Supply chain", "Espionnage", "SUNBURST", "SEC"]
summary: "Le 13 décembre 2020, FireEye révélait que des mises à jour piégées du logiciel Orion de SolarWinds distribuaient une porte dérobée. Cinq ans plus tard, retour sur une attaque attribuée au renseignement extérieur russe et sur le bras de fer judiciaire qui s'est éteint en novembre 2025."
authors:
    - "gabin"
---

Le 13 décembre 2020, FireEye révèle une campagne d'intrusion mondiale : des mises à jour piégées du logiciel de supervision Orion, édité par SolarWinds, installent chez les clients une porte dérobée baptisée SUNBURST. La CISA émet le même jour une directive d'urgence ordonnant aux agences civiles fédérales de déconnecter Orion. Le lendemain, SolarWinds confirme dans un rapport à la SEC que la faille a été introduite entre mars et juin 2020 dans son système de construction logicielle, et que moins de 18 000 clients, sur plus de 300 000, ont pu installer une version vulnérable.

![Chronologie des cinq ans de suites de l'affaire SolarWinds](chronologie.png)

## Une porte dérobée signée

SUNBURST se cachait dans un composant d'Orion signé numériquement par SolarWinds : les mises à jour piégées passaient les contrôles. Une fois installé, le code restait dormant jusqu'à deux semaines, puis contactait ses serveurs de commande via des sous-domaines d'`avsvmcloud.com`, en imitant le trafic légitime du logiciel. FireEye a observé des victimes dans les administrations, le conseil, la technologie, les télécoms et les industries extractives, en Amérique du Nord, en Europe, en Asie et au Moyen-Orient.

## L'attribution et la réponse publique

Le 15 avril 2021, le gouvernement américain attribue officiellement l'attaque au SVR, le renseignement extérieur russe.

![Le bloc d'attribution au SVR sur la page de la directive CISA 21-01](attribution-svr.png)
*La [directive d'urgence 21-01 de la CISA](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise-closed), mise à jour le 15 avril 2021.*

Moins d'un mois plus tard, le décret 14028 sur la cybersécurité demande de documenter la chaîne logicielle, notamment par une nomenclature des composants (SBOM) fournie à l'acheteur.

## Le bras de fer judiciaire s'éteint

En octobre 2023, la SEC engage une action en justice contre SolarWinds et son responsable de la sécurité, Timothy Brown, pour fraude : elle leur reproche d'avoir surestimé les pratiques de cybersécurité de l'entreprise auprès des investisseurs. En juillet 2024, un juge fédéral rejette l'essentiel des griefs, y compris tous ceux qui visent Timothy Brown, ne laissant subsister que celui qui porte sur la déclaration de sécurité publiée sur le site de SolarWinds. En novembre 2025, la SEC abandonne définitivement l'action.

Reste une question ouverte : combien de victimes au total ? FireEye écrivait dès décembre 2020 s'attendre à des victimes supplémentaires, sans jamais publier de liste exhaustive.

## Sources

- [FireEye : révélation de la porte dérobée SUNBURST, 13 décembre 2020](https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor)
- [SolarWinds : rapport 8-K déposé à la SEC, 14 décembre 2020](https://www.sec.gov/Archives/edgar/data/1739942/000162828020017451/swi-20201214.htm)
- [CISA : directive d'urgence 21-01](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise-closed)
- [CISA : alerte AA20-352A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)
- [Décret 14028 du 12 mai 2021 (Federal Register)](https://www.federalregister.gov/documents/2021/05/17/2021-10460/improving-the-nations-cybersecurity)
- [SEC : communiqué du 30 octobre 2023](https://www.sec.gov/newsroom/press-releases/2023-227)
- [Tribunal fédéral de New York (SDNY) : opinion du 18 juillet 2024](https://www.nysd.uscourts.gov/sites/default/files/2024-07/SolarWinds%20Opinion%20(Dkt.%20125).pdf)
- [SEC : abandon de l'action, 20 novembre 2025](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-26423)
