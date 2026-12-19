---
title: "Pologne : une cyberattaque destructive frappe le réseau électrique en plein hiver"
coverTitle: "Réseau électrique attaqué"
coverKicker: "Pologne · 29 décembre 2025"
date: 2026-01-13
showHero: False
tags: ["Pologne", "Réseau électrique", "Wiper", "FSB", "Infrastructure critique"]
summary: "Le 29 décembre 2025, une cyberattaque coordonnée et destructive vise plus de 30 parcs renouvelables polonais et une centrale de cogénération, sans couper la production. Révélée mi-janvier, elle est attribuée en juillet 2026 par Londres et l'UE au Centre 16 du FSB."
authors:
    - "gabin"
---

Le 29 décembre 2025, en pleine vague de froid, une cyberattaque coordonnée frappe le secteur énergétique polonais : plus de 30 parcs éoliens et photovoltaïques, une grande centrale de cogénération qui fournit de la chaleur à près de 500 000 clients, et une entreprise du secteur manufacturier. Révélée le 13 janvier 2026 par le gouvernement polonais, l'attaque est purement destructive — le CERT polonais la compare à un « incendie volontaire » — mais ne coupe ni l'électricité ni le chauffage.

![Chronologie de l'attaque et de ses suites](chronologie.png)

## Des automates détruits, pas de blackout

Sur les parcs, l'attaquant entre par des pare-feu FortiGate dont le VPN est exposé sur internet sans double authentification, puis exploite les identifiants par défaut des automates et des postes de supervision. Firmwares corrompus, fichiers supprimés, équipements réinitialisés en usine : les parcs perdent la communication avec le gestionnaire du réseau de distribution et la téléconduite, mais continuent de produire. Dans la centrale, infiltrée depuis le printemps 2025, un wiper nommé « DynoWiper » est distribué par stratégie de groupe ; l'EDR bloque son exécution et arrête la destruction sur plus de 100 machines.

## Sandworm ou FSB ?

ESET attribue DynoWiper à Sandworm, un groupe lié au renseignement militaire russe (GRU), avec une confiance moyenne. Le CERT Polska relie plutôt l'infrastructure de l'attaque à un cluster suivi sous les noms de Berserk Bear et Static Tundra, associé au FSB. Le 13 juillet 2026, Londres et les États membres de l'UE attribuent officiellement l'attaque au Centre 16 du FSB.

![Extrait du communiqué du gouvernement britannique](communique-gouvernement-uk.png)
*Le [communiqué du gouvernement britannique](https://www.gov.uk/government/news/uk-sanctions-russian-spies-behind-cyber-attack-on-britain) du 14 décembre 2026.*

## Un an plus tard, des sanctions

Le 14 décembre 2026, Londres sanctionne le Centre 16, qu'il accuse aussi d'une cyberattaque de juin 2026 contre le secteur énergétique britannique. Selon ce communiqué, l'attaque polonaise aurait pu laisser 500 000 personnes sans électricité en plein hiver ; le CERT polonais parle, lui, de la chaleur fournie à près de 500 000 clients. Pour les opérateurs, le rapport du CERT polonais et l'alerte de la CISA du 10 février 2026 appellent à changer les identifiants par défaut, à vérifier les firmwares et à sécuriser les accès distants.

## Sources

- [Rapport d'incident du CERT Polska, 30 janvier 2026](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/) et [rapport technique PDF](https://cert.pl/uploads/docs/CERT_Polska_Energy_Sector_Incident_Report_2025.pdf)
- [ESET Research : DynoWiper, 23 janvier 2026](https://www.welivesecurity.com/en/eset-research/eset-research-sandworm-cyberattack-poland-power-grid-late-2025/) et [analyse technique, 30 janvier 2026](https://www.welivesecurity.com/en/eset-research/dynowiper-update-technical-analysis-attribution/)
- [Alerte de la CISA, 10 février 2026](https://www.cisa.gov/news-events/alerts/2026/02/10/poland-energy-sector-cyber-incident-highlights-ot-and-ics-security-gaps)
- [NCSC : attribution au Centre 16 du FSB, 13 juillet 2026](https://www.ncsc.gov.uk/news/uk-and-allies-urge-critical-sectors-to-improve-defences-against-russian-intelligence-targeting)
- [Communiqué du gouvernement britannique, 14 décembre 2026](https://www.gov.uk/government/news/uk-sanctions-russian-spies-behind-cyber-attack-on-britain)
- [The Moscow Times : révélation de l'attaque, 14 janvier 2026](https://www.themoscowtimes.com/2026/01/14/poland-accuses-russia-of-launching-major-cyberattack-on-energy-grid-a91682)
