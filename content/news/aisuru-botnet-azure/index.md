---
title: "Aisuru : un botnet d'objets connectés envoie 15,7 Tbit/s sur Azure"
coverTitle: "Botnet Aisuru"
coverKicker: "DDoS · 15,7 Tbit/s"
date: 2025-11-17
showHero: False
tags: ["DDoS", "Botnet", "Aisuru", "Azure", "Objets connectés"]
summary: "Le 24 octobre 2025, Azure a bloqué automatiquement une attaque DDoS de 15,72 Tbit/s contre un seul point d'accès en Australie, la plus grosse jamais observée dans le cloud selon Microsoft. Elle provenait du botnet Aisuru, fait de routeurs et de caméras compromis."
authors:
    - "gabin"
---

Le 24 octobre 2025, la protection DDoS d'Azure a détecté et bloqué automatiquement une attaque de 15,72 Tbit/s, soit près de 3,64 milliards de paquets par seconde, qui visait un seul point d'accès en Australie. Microsoft, qui révèle l'attaque le 17 novembre, la présente comme la plus grosse jamais observée dans le cloud. Elle provenait du botnet Aisuru.

![Attaques DDoS liées au botnet Aisuru en 2025, en térabits par seconde](records-aisuru.png)

## Un botnet de routeurs et de caméras

Microsoft décrit Aisuru comme un botnet de la famille Mirai, version « turbo » : des routeurs et des caméras domestiques compromis, surtout chez des fournisseurs d'accès résidentiels américains. L'attaque contre Azure est partie de plus de 500 000 adresses IP, avec un flot de paquets UDP à très haut débit vers une adresse IP publique précise. Peu d'usurpation d'adresses sources et des ports sources aléatoires : cela a simplifié le traçage.

Krebs on Security, qui le suit depuis sa première apparition documentée en août 2024, estimait en octobre son parc à environ 300 000 machines, surtout des appareils grand public au firmware obsolète ou aux réglages d'usine. Aisuru se loue : dès août 2024, ses opérateurs proposaient sur Telegram des abonnements de 150 dollars par jour à 600 dollars par semaine.

![Extrait du billet de Microsoft qui révèle l'attaque](capture-microsoft.png)
*Le [billet de Microsoft](https://techcommunity.microsoft.com/blog/azureinfrastructureblog/defending-the-cloud-azure-neutralized-a-record-breaking-15-tbps-ddos-attack/4470422) du 17 novembre 2025.*

## Ce que ça change

Pour Microsoft, les attaquants grandissent avec Internet lui-même, au rythme de la fibre et des objets connectés plus puissants. En mai, Cloudflare avait bloqué un précédent record de 7,3 Tbit/s ; le 6 octobre, les opérateurs d'Aisuru ont fait la démonstration de 29,6 Tbit/s contre un serveur de mesure. À ces volumes, seule une protection répartie à l'échelle d'un très grand réseau tient, et la détection doit être automatique.

Microsoft recommande de vérifier la protection des applications exposées sur Internet et de tester leur défense par des simulations régulières. Côté particuliers, changer les mots de passe par défaut et mettre à jour le firmware des routeurs et caméras retire des munitions à ces botnets.

## Sources

- [Microsoft : « Defending the cloud: Azure neutralized a record-breaking 15 Tbps DDoS attack » (17 novembre 2025)](https://techcommunity.microsoft.com/blog/azureinfrastructureblog/defending-the-cloud-azure-neutralized-a-record-breaking-15-tbps-ddos-attack/4470422)
- [Krebs on Security : l'attaque de 6,3 Tbit/s contre KrebsOnSecurity (20 mai 2025)](https://krebsonsecurity.com/2025/05/krebsonsecurity-hit-with-near-record-6-3-tbps-ddos/)
- [Krebs on Security : Aisuru sature les FAI américains (10 octobre 2025)](https://krebsonsecurity.com/2025/10/ddos-botnet-aisuru-blankets-us-isps-in-record-ddos/)
- [Cloudflare : le record de 7,3 Tbit/s bloqué en mai 2025](https://blog.cloudflare.com/defending-the-internet-how-cloudflare-blocked-a-monumental-7-3-tbps-ddos/)
