---
title: "7,3 Tbit/s en 45 secondes : le nouveau record de DDoS"
coverTitle: "7,3 Tbit/s"
coverKicker: "Record DDoS"
date: 2025-07-17
showHero: false
tags: ["DDoS", "Cloudflare", "Amplification", "Botnet"]
summary: "Cloudflare a bloqué en mai une attaque DDoS de 7,3 Tbit/s contre un hébergeur. L'occasion d'expliquer comment on atteint de tels volumes, entre botnets et amplification."
authors:
  - "lucas"
---

Mi-mai 2025, Cloudflare a bloqué l'attaque DDoS la plus volumineuse jamais rendue publique : 7,3 térabits par seconde au pic. Elle visait un hébergeur client de Cloudflare et n'a duré que 45 secondes, mais elle a envoyé 37,4 téraoctets de trafic sur une seule adresse IP. Le précédent record, 6,5 Tbit/s, datait du mois d'avril.

## D'où vient le trafic

Le trafic provenait de plus de 122 000 adresses IP réparties dans 161 pays, dont près de la moitié au Brésil et au Vietnam. L'essentiel était un flot de paquets UDP envoyé directement par un botnet, sans doute de type Mirai, composé d'objets connectés compromis (caméras, enregistreurs, box).

Une petite partie venait de la technique de l'amplification, qui consiste à faire travailler des serveurs innocents pour l'attaquant.

## L'amplification, en bref

Certains protocoles UDP répondent à une petite requête par une réponse beaucoup plus grosse. Comme UDP ne vérifie pas l'adresse de l'expéditeur, l'attaquant envoie ses requêtes en se faisant passer pour la victime. Les serveurs répondent tous à la victime.

NTP en est l'exemple classique : la commande `monlist` des anciennes versions de `ntpd` renvoie la liste des 600 dernières machines qui ont contacté le serveur, soit une réponse plusieurs centaines de fois plus grosse que la requête. D'autres protocoles mal exposés (DNS, CLDAP, SSDP, memcached) jouent le même rôle avec des facteurs variables. Dans l'attaque de mai, Cloudflare a notamment relevé des vecteurs passant par Portmap et RIPv1.

## Ce qu'on peut en retenir

À ces volumes, aucune infrastructure d'entreprise ne tient seule : seule une protection répartie sur un très grand réseau (le principe de l'anycast utilisé par Cloudflare, Akamai et d'autres) peut absorber le trafic, et la détection doit être automatique puisque l'attaque est terminée avant qu'un humain ait le temps de réagir.

À l'autre bout de la chaîne, chacun peut éviter de fournir des munitions : désactiver `monlist` ou mettre à jour `ntpd`, ne pas exposer sur Internet des services UDP qui n'ont pas à l'être, et changer les mots de passe par défaut des objets connectés qui alimentent les botnets.

## Sources

- [Le récit de l'attaque par Cloudflare](https://blog.cloudflare.com/defending-the-internet-how-cloudflare-blocked-a-monumental-7-3-tbps-ddos/)
- [L'amplification NTP expliquée (Cloudflare)](https://www.cloudflare.com/fr-fr/learning/ddos/ntp-amplification-ddos-attack/)
