---
title: "PaperCut NG et MF : des serveurs exposés à Internet attaqués, pas de correctif avant le 29 décembre"
coverTitle: "PaperCut attaqué"
coverKicker: "CERTFR-2026-ALE-025"
date: 2026-12-24
showHero: False
tags: ["PaperCut", "CERT-FR", "Zero-day", "IA", "Impression"]
summary: "L'éditeur du logiciel de gestion d'impression PaperCut NG/MF signale l'exploitation ciblée de serveurs accessibles depuis Internet. Le correctif n'arrive que le 29 décembre : d'ici là, il faut couper l'accès depuis Internet et chercher des traces d'intrusion."
authors:
    - "gabin"
---

Le 24 décembre, PaperCut a annoncé une mise à jour de sécurité de ses logiciels de gestion d'impression NG et MF, prévue le 29 décembre à 10 h, heure de Sydney (le 28 à 23 h UTC). L'éditeur dit avoir connaissance d'« exploitations ciblées » de serveurs accessibles depuis Internet, au moyen d'attaques en plusieurs étapes « générées par intelligence artificielle ». Le CERT-FR a relayé l'alerte le jour même. Aucun nombre de victimes n'est donné.

## Qui est concerné

Toutes les versions de NG et MF jusqu'à 26.0.7 et 25.0.14, y compris celles du 10 décembre. Rien n'est prévu pour la version 24 et les précédentes : il faut passer à la version 26. PaperCut Hive, Pocket, Mobility Print et Print Deploy ne sont pas touchés.

Selon PaperCut, les chaînes d'exploitation ont été trouvées par des experts extérieurs et par le laboratoire de recherche en sécurité d'Anthropic, qui a repéré l'activité et reproduit des exploits dans son laboratoire avec l'aide de son modèle Claude.

![Graphique en barres : victimes de la campagne d'août contre PaperCut par pays, dont 31 en France](victimes-aout.png)

C'est la deuxième campagne assistée par IA contre ces serveurs en quelques mois. Celle lancée le 31 août avait touché au moins 440 serveurs dans 48 pays, dont 31 victimes en France, selon GreyNoise. PaperCut dit ne rien savoir de l'identité des attaquants.

## Ce qu'il faut faire

![Extrait de l'alerte CERTFR-2026-ALE-025 : bloquer toutes les connexions entrantes depuis Internet et passer par un VPN pour l'accès à distance](alerte-certfr.png)
*Extrait de l'[alerte CERTFR-2026-ALE-025](https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/) du CERT-FR, 24 décembre 2026.*

- **Bloquer tout accès depuis Internet** au serveur, y compris par un proxy inverse. Pour l'accès à distance, passer par un VPN : changer de port ne protège pas.
- Chercher les traces listées par l'éditeur : comptes administrateurs inconnus, extensions inconnues dans `server/lib-ext/`, fichier `server.log` absent ou tronqué, redémarrages inexpliqués, connexions sortantes vers des adresses inconnues, dont 89.124.117.240.
- Installer **26.0.8 ou 25.0.15**, disponibles depuis le 29 décembre : selon PaperCut, des robots savent désormais exploiter un correctif en 24 à 48 heures.

En cas de compromission, l'éditeur conseille de réinstaller entièrement le serveur à partir d'une sauvegarde antérieure à l'intrusion.

*Mise à jour du 29/12 : les versions 26.0.8 et 25.0.15 sont sorties. Le [bulletin de PaperCut](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) décrit sept failles, dont deux notées 9,2 sur 10, que les attaques enchaînaient jusqu'à quatre pour exécuter du code à distance. L'éditeur fait état d'un « petit nombre » d'attaques.*

*Mise à jour du 30/12 : la CISA a inscrit quatre failles de PaperCut NG/MF dans son [catalogue des failles exploitées](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) : trois du bulletin du 29 décembre et CVE-2026-94182, corrigée dès le 10 décembre. Les agences fédérales américaines ont jusqu'au 2 janvier pour corriger les deux plus graves, CVE-2026-94182 et CVE-2026-160619.*

## Sources

- [CISA : catalogue des failles exploitées (KEV), ajouts du 30 décembre 2026](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [PaperCut : bulletin de sécurité du 29 décembre 2026](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)
- [PaperCut : annonce de la mise à jour du 29 décembre](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)
- [Alerte du CERT-FR CERTFR-2026-ALE-025](https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)
- [PaperCut : bulletin de sécurité du 10 décembre 2026](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)
- [GreyNoise : la campagne d'août contre PaperCut NG/MF](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)
