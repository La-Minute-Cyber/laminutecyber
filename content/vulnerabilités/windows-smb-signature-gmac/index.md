---
title: "Windows : la signature SMB peut être contrefaite, pas de correctif, Microsoft publie trois contournements"
coverTitle: "Signature SMB"
coverKicker: "CVE-2026-126983 · ADV260003"
date: 2026-12-23
format: "article"
une: 2026-12-28
showHero: False
tags: ["Windows", "SMB", "Samba", "Microsoft", "CVE"]
summary: "Une faiblesse du protocole SMB 3.1.1 permet à un attaquant qui intercepte le trafic de contrefaire des messages signés avec AES-GMAC. Samba a corrigé le 10 décembre ; Windows attend son correctif et Microsoft conseille d'imposer le chiffrement SMB d'ici là."
authors:
    - "gabin"
---

Le 23 décembre, Microsoft a publié l'avis ADV260003 sur la faille CVE-2026-126983 (score CVSS de 7,4) : la signature des échanges SMB, le protocole des partages de fichiers Windows, peut être contrefaite quand elle utilise l'algorithme AES-GMAC. Sont concernés Windows 11 (versions 23H2 à 26H2) ainsi que Windows Server 2022 et 2025. Il n'y a pas encore de correctif. La faille est publique, mais Microsoft ne signale pas d'exploitation et la juge « moins probable ».

## Ce qui ne va pas

![Schéma en quatre étapes : négociation d'AES-GMAC, rattachement de la session à une nouvelle connexion, réutilisation du nonce, signatures contrefaites](mecanisme.png)

GMAC n'est sûr que si le même nonce n'est jamais réutilisé avec la même clé. Or, en SMB 3.1.1, ce nonce dépend du numéro du message, qui repart de zéro quand une session est rattachée à une nouvelle connexion. Selon l'équipe Samba, c'est un défaut du protocole lui-même, pas d'un logiciel en particulier. L'attaquant doit déjà pouvoir intercepter le trafic de la victime, mais il n'a besoin d'aucun compte sur le serveur. Il peut alors lire, modifier ou supprimer les fichiers auxquels l'utilisateur a accès.

C'est gênant parce que Windows 11 et Server 2022 négocient AES-GMAC automatiquement entre machines compatibles, et que la signature est obligatoire par défaut dans Windows 11 24H2 (éditions Pro, Entreprise et Éducation) : c'est elle qui protège contre les attaques par relais.

## Ce qu'il faut faire

Microsoft propose trois contournements :

- **imposer le chiffrement SMB** sur les serveurs et les clients. C'est la seule option sûre pour les systèmes en SMB sur RDMA, qui plantent (écran bleu 0x27) avec un autre algorithme de signature ;
- retirer AES-GMAC de l'ordre des algorithmes de signature, pour se replier sur AES-CMAC (redémarrage nécessaire) ;
- désactiver SMB Multichannel, au prix de fortes pertes de performances avec plusieurs cartes réseau ou en RDMA.

Microsoft recommande aussi de restreindre le port 445 aux réseaux de confiance. Côté Linux et NAS, Samba a retiré AES-GMAC le 10 décembre (versions 4.25.3, 4.24.10 et 4.23.14). Toutes les versions depuis la 4.15.0 sont concernées, et le CERT-FR a relayé ces correctifs le 11 décembre. Le 17 décembre, Samba a publié d'autres correctifs : **mettre à jour vers 4.25.4, 4.24.11 ou 4.23.15**. Microsoft n'a pas daté son correctif ; le prochain Patch Tuesday tombe le 12 janvier.

## Sources

- [Microsoft : avis ADV260003](https://msrc.microsoft.com/update-guide/advisory/ADV260003)
- [Samba : avis CVE-2026-126983](https://www.samba.org/samba/security/CVE-2026-126983.html)
- [CERT-FR : avis CERTFR-2026-AVI-1727 sur Samba](https://cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1727/)
- [Samba : versions de sécurité du 17 décembre](https://www.samba.org/samba/history/security.html)
- [Microsoft Learn : la signature SMB](https://learn.microsoft.com/fr-fr/windows-server/storage/file-server/smb-signing)
- [Microsoft Learn : sécurité SMB et AES-128-GMAC](https://learn.microsoft.com/fr-fr/windows-server/storage/file-server/smb-security)
