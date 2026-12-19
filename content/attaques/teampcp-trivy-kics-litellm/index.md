---
title: "Trivy, KICS et LiteLLM : des outils de sécurité compromis en une semaine"
coverTitle: "Trivy, KICS, LiteLLM"
coverKicker: "Supply chain · 19-24 mars 2026"
date: 2026-03-24
showHero: False
tags: ["Supply chain", "GitHub Actions", "Trivy", "KICS", "LiteLLM", "PyPI"]
summary: "Entre le 19 et le 24 mars 2026, un même attaquant a piégé le scanner Trivy, l'action GitHub de KICS puis deux versions de LiteLLM sur PyPI. Le code malveillant volait les secrets accessibles aux machines qui l'exécutaient."
authors:
    - "gabin"
---

Entre le 19 et le 24 mars 2026, un même attaquant a piégé coup sur coup trois outils de sécurité : le scanner Trivy d'Aqua Security, l'action GitHub de KICS (Checkmarx), puis deux versions de LiteLLM sur PyPI. À chaque fois, le code volait les secrets accessibles aux machines qui l'exécutaient.

## Une semaine, trois cibles

![Chronologie des compromissions, du 19 au 24 mars 2026](chronologie.png)

Le 19 mars, une version piégée de Trivy (0.69.4) est publiée ; 76 des 77 tags de trivy-action et les 7 de setup-trivy pointent vers un voleur d'identifiants. Le 23 mars, entre 12 h 58 et 16 h 50 UTC, les 35 tags de l'action GitHub de KICS subissent le même sort. Le 24 mars, les versions 1.82.7 et 1.82.8 de LiteLLM, publiées sur PyPI, embarquent un voleur de secrets actif dès l'import.

## Le même mode opératoire

![Extrait de l'avis de sécurité GHSA-69fq-xp46-6x23](avis-github.png)
*L'[avis GHSA-69fq-xp46-6x23](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23), publié par Aqua Security le 21 mars 2026.*

Partout, la même recette : des identifiants volés (jeton privilégié, compte de service) repoussent des tags vers des commits piégés, et les pipelines tournent sans rien changer. Le code vide la mémoire du processus Runner.Worker, balaie clés SSH, identifiants cloud, jetons Kubernetes et fichiers .env, chiffre le butin (AES-256 puis RSA-4096) et l'envoie vers des domaines imitant les victimes : scan.aquasecurtiy.org, checkmarx.zone, models.litellm.cloud. À défaut, il dépose le butin dans un dépôt public « tpcp-docs » sur le compte de la victime. Wiz estime avec une confiance élevée que c'est le même acteur partout (même clé RSA) ; le code se fait appeler « TeamPCP Cloud stealer », sans attribution officielle confirmée.

## Ce qu'il faut faire

- Épingler les actions GitHub à un SHA de commit complet, jamais à un tag.
- Si un pipeline a exécuté une version touchée, traiter tous ses secrets accessibles comme compromis et les renouveler.
- Revenir à des versions saines : Trivy 0.69.3, trivy-action 0.35.0, setup-trivy 0.2.6, LiteLLM 1.82.6 ou antérieur (l'image Docker officielle n'est pas affectée).
- Chercher des dépôts « tpcp-docs » ou « docs-tpcp » dans son organisation GitHub.

Checkmarx date l'accès à ses dépôts du 19 mars, via l'attaque contre Trivy ; LiteLLM pense que la compromission vient de la dépendance Trivy utilisée dans son propre pipeline de scan. Parti fin février d'une mauvaise configuration des GitHub Actions de Trivy, l'attaquant a survécu à la rotation des identifiants du 1er mars, non atomique : une rotation incomplète ne ferme pas une porte d'entrée.

## Sources

- [Avis GitHub GHSA-69fq-xp46-6x23 / CVE-2026-33634 (Aqua Security)](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)
- [Blog Aqua Security : chronologie et analyse de l'attaque contre Trivy](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/)
- [Wiz Research : compromission de l'action GitHub de KICS](https://www.wiz.io/blog/teampcp-attack-kics-github-action)
- [Page d'incident de Checkmarx](https://checkmarx.com/blog/ongoing-security-updates/)
- [Avis PYSEC-2026-2 sur litellm](https://github.com/pypa/advisory-database/blob/main/vulns/litellm/PYSEC-2026-2.yaml)
- [Blog LiteLLM : security update de mars 2026](https://docs.litellm.ai/blog/security-update-march-2026)
