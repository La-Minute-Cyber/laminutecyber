---
title: "Discord : des pièces d'identité exposées via le prestataire de son support"
coverTitle: "Pièces d'identité exposées"
coverKicker: "Discord · 9 octobre 2025"
date: 2025-10-09
showHero: False
tags: ["Discord", "Fuite de données", "Vérification d'âge", "Sous-traitant", "Extorsion"]
summary: "Un prestataire du support client de Discord, 5CA, a été compromis. Environ 70 000 utilisateurs ont pu voir leurs photos de pièce d'identité exposées, envoyées pour des recours liés à la vérification d'âge. Discord refuse de payer la rançon réclamée."
authors:
    - "gabin"
---

Début octobre, Discord a révélé la compromission d'un de ses prestataires de support client. Son communiqué du 3 octobre, mis à jour le 9, nomme 5CA et chiffre à environ 70 000 les utilisateurs dont des photos de pièce d'identité ont pu être exposées, envoyées pour des recours liés à la vérification d'âge. Il ne s'agit pas, précise Discord, d'une compromission de ses propres systèmes.

![Chaîne de la fuite, du recours d'âge à l'extorsion](chaine-fuite.png)

## Ce qui a fuité

D'après le communiqué, les données potentiellement touchées sont celles du système de support : nom, pseudo, e-mail, adresses IP, messages avec les agents et, pour certains comptes, une facturation limitée (type de paiement, quatre derniers chiffres de la carte, historique d'achats). Discord assure que les numéros de carte complets, les mots de passe et les messages au-delà des échanges avec le support n'ont pas été touchés.

![Extrait du communiqué de Discord](communique-discord.png)
*Le [communiqué de Discord](https://discord.com/press-releases/update-on-security-incident-involving-third-party-customer-service), mis à jour le 9 octobre 2025.*

## Une tentative d'extorsion

L'attaquant réclamait une rançon ; Discord refuse de payer et l'a dit publiquement. Selon la BBC, Discord a aussi démenti qu'il s'agisse d'un rançongiciel. Des attaquants ont revendiqué des chiffres bien plus élevés — 5,5 millions d'utilisateurs et 2,1 millions de photos d'identité, selon BleepingComputer — que Discord qualifie d'inexacts, dans le cadre d'une tentative d'extorsion. Zendesk, dont la plateforme sert de support, dément toute compromission de ses systèmes. Le vecteur exact de l'intrusion n'est pas confirmé.

## Ce qu'il faut faire

Si vous avez contacté le support de Discord, surveillez votre boîte mail : les personnes concernées sont prévenues par un e-mail de `noreply@discord.com`, et Discord ne contacte pas par téléphone. Méfiance envers tout appel se présentant comme le support. Une pièce d'identité exposée ne se change pas comme un mot de passe : restez attentif aux usurpations d'identité.

Reste une question sans réponse : pourquoi ces photos étaient-elles conservées chez le prestataire, alors que Discord affirme supprimer les images dès que le groupe d'âge est confirmé dans son parcours de vérification ? BleepingComputer l'a demandé, sans réponse. La vérification d'âge se généralisant — requise au Royaume-Uni depuis juillet 2025 pour certains contenus, testée ailleurs —, chaque contrôle crée un gisement de données sensibles chez des sous-traitants.

## Sources

- [Communiqué de Discord](https://discord.com/press-releases/update-on-security-incident-involving-third-party-customer-service) (3 octobre 2025, mis à jour le 9 octobre)
- [Discord : adaptation au Online Safety Act britannique](https://discord.com/safety/adapting-discord-for-the-uk-online-safety-act) (21 juillet 2025)
- [BleepingComputer : revendications des attaquants et déclaration de Discord](https://www.bleepingcomputer.com/news/security/hackers-claim-discord-breach-exposed-data-of-55-million-users/) (8 octobre 2025)
- [BBC : démenti de Zendesk et position de Discord](https://www.bbc.com/news/articles/c8jmzd972leo) (9 octobre 2025)
