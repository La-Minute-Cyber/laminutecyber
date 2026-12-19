---
title: "Microsoft et CrowdStrike publient une table de correspondance des noms de groupes APT"
coverTitle: "Noms de groupes APT"
coverKicker: "Microsoft × CrowdStrike"
date: 2025-06-03
tags: ["Threat intelligence", "APT", "Microsoft", "CrowdStrike"]
summary: "Un même groupe d'attaquants peut porter dix noms selon l'éditeur qui le suit. Microsoft et CrowdStrike ont commencé à relier leurs nomenclatures, avec plus de 80 groupes déjà mis en correspondance."
authors:
    - "lucas"
---

Microsoft et CrowdStrike ont annoncé le 2 juin un travail commun pour faire correspondre les noms qu'ils donnent aux groupes d'attaquants. Plus de 80 groupes ont déjà été rapprochés, et le résultat est publié sous la forme d'une table de correspondance.

## Le problème

Chaque éditeur de threat intelligence a sa propre nomenclature. Le groupe lié au renseignement extérieur russe s'appelle APT29 chez Mandiant, Cozy Bear chez CrowdStrike, Midnight Blizzard chez Microsoft, et porte encore d'autres noms ailleurs. Même chose pour APT28, alias Fancy Bear, Forest Blizzard ou Sofacy.

Pour une équipe de défense qui lit plusieurs rapports, ça complique tout : il faut d'abord comprendre que deux rapports parlent du même acteur avant de pouvoir croiser leurs indicateurs. Et parfois, deux éditeurs regroupent les activités différemment, si bien qu'un nom chez l'un recouvre deux groupes chez l'autre.

## Ce qui change

Les deux entreprises gardent leurs noms. Elles ne créent pas de standard commun, mais une table qui dit « notre groupe X correspond à votre groupe Y ». Les rapprochements sont faits par leurs analystes, à partir de leurs données respectives. Google (Mandiant) et Palo Alto Networks (Unit 42) ont indiqué qu'ils contribueraient aussi.

Pour un SOC, c'est surtout un gain de temps lors de la lecture des rapports et de la corrélation des sources. La table reste limitée aux groupes que les deux éditeurs suivent en commun. Pour une vision plus large, la page « Groups » de MITRE ATT&CK recense déjà les alias connus de nombreux groupes.

## Sources

- [Annonce de Microsoft](https://www.microsoft.com/en-us/security/blog/2025/06/02/announcing-a-new-strategic-collaboration-to-bring-clarity-to-threat-actor-naming/)
- [Annonce de CrowdStrike](https://www.crowdstrike.com/en-us/blog/crowdstrike-and-microsoft-unite-to-deconflict-cyber-threat-attribution/)
- [Groupes recensés par MITRE ATT&CK](https://attack.mitre.org/groups/)
