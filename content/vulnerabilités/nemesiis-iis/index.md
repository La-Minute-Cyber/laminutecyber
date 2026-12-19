---
title: "NemesIIS : une faille IIS exploitée à grande échelle avec l'aide de l'IA"
coverTitle: "NemesIIS"
coverKicker: "CVE-2026-142748"
date: 2026-12-16
showHero: False
tags: ["Microsoft", "IIS", "ASP.NET", "CVE", "Intelligence artificielle", "CISA"]
summary: "Corrigée le 8 décembre, une faille critique d'ASP.NET sur IIS a été exploitée dès le lendemain à grande échelle, des attaquants s'appuyant sur un framework d'IA. Environ 80 administrations américaines sont touchées ; le ministère de la Justice confirme une intrusion le 16 décembre."
authors:
    - "gabin"
---

Le 8 décembre, Microsoft corrige CVE-2026-142748, baptisée « NemesIIS » : une injection de code dans ASP.NET sur .NET Framework, notée 9,8 sur 10, qui permet d'exécuter du code à distance sur un serveur IIS sans authentification, d'une seule requête HTTP, y compris en configuration par défaut. Dès le 9 décembre, la faille est exploitée massivement. Le 16 décembre, le ministère américain de la Justice confirme avoir été touché.

![Chronologie de la faille NemesIIS, du signalement à la confirmation du DoJ](chronologie.png)

## Une faille trouvée avec l'aide de l'IA

Adam Kues, chercheur de Searchlight Cyber, l'a découverte en s'appuyant sur des modèles d'OpenAI pour analyser IIS, puis signalée à Microsoft le 2 décembre. Elle réside dans la compilation à la volée d'ASP.NET : une requête forgée y injecte du code, compilé puis exécuté avec les privilèges de l'application. .NET 5 et ASP.NET Core ne sont pas concernés.

## Une exploitation industrialisée

Microsoft a observé des attaquants utiliser ARTEX, un framework offensif « agentique » qui enchaîne scan, exploitation et post-intrusion sans intervention humaine. Devenue visible parce que les attaquants ont exposé leurs données en ligne, la campagne toucherait environ 80 administrations américaines (NASA, département de l'Énergie, Office des brevets), selon Reuters. Le 16 décembre, le DoJ confirme une intrusion sur un ancien système d'alerte d'urgence en cours de retrait, mis hors ligne ; des numéros de téléphone et des messages auraient été dérobés, selon la société Gambit Security.

## Ce qu'il faut faire

- Appliquer la mise à jour .NET Framework du 8 décembre puis **redémarrer le serveur** : redémarrer IIS ne suffit pas, précise Microsoft.
- Après correctif, renouveler les clés machine ASP.NET : patcher ne retire pas un accès déjà obtenu avec des clés volées.
- Surveiller les journaux IIS et WAF : requêtes à guillemets encodés ou ponctuation Unicode dans les chemins.

Ajoutée au catalogue KEV de la CISA dès le 9 décembre (échéance au 12 décembre pour les agences fédérales, usage en rançongiciel avéré), la faille sert déjà, observait Microsoft le 15 décembre, à un ver qui se propage de serveur en serveur : corriger ne suffit plus, il faut aussi chercher des signes de compromission.

## Sources

- [MSRC : CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)
- [Blog Microsoft Security : exploitation, mitigation et guidance](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)
- [Alerte de la CISA du 10 décembre 2026](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching)
- [Catalogue KEV de la CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-142748)
- [Searchlight Labs : NemesIIS, the path to RCE in Microsoft IIS](https://www.slcyber.io/research/nemesiis-writeup)
- [CERT-FR : CERTFR-2026-ALE-020](https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-020)
- [CNBC : confirmation du DoJ, 16 décembre 2026](https://www.cnbc.com/2026/12/16/justice-department-breached-as-part-of-ai-powered-hacking-wave.html)
