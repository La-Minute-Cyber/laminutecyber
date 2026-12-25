# Écrire pour La Minute Cyber

Les articles courts se lisent en une à deux minutes. Les dossiers approfondissent un sujet avec une chronologie, une analyse et des sources vérifiables. Dans les deux formats, on explique ce qui s'est passé, pourquoi ça compte et quoi faire.

## Le ton

- On écrit comme on l'expliquerait à un collègue : phrases complètes, mots précis, pas de formules toutes faites.
- Pas d'emoji dans les titres ni les intertitres.
- Pas de séparateurs `---` entre les sections.
- Le gras sert rarement, pour une information qu'on ne doit pas rater (une version à installer, par exemple).
- De la prose d'abord. Les listes servent aux versions touchées, aux étapes à suivre ou aux chiffres à comparer.
- Pas de section « En résumé » ou « Conclusion » qui répète l'introduction. Le dernier paragraphe apporte quelque chose : l'action à mener, la question ouverte, la suite attendue.
- À bannir : « tournant majeur », « nouvelle ère », « plus qu'un simple… », « dans un monde hyper-connecté », « 👉 », les rafales de superlatifs.

## La structure

1. Un premier paragraphe qui dit l'essentiel : qui, quoi, quand, la gravité.
2. Deux ou trois intertitres concrets (« Ce qui ne va pas », « Qui est concerné », « Ce qu'il faut faire ») plutôt que génériques.
3. Une section « Sources » avec les sources primaires : CERT-FR, NVD, éditeur, chercheur, document officiel. Un article de presse seulement s'il apporte une information introuvable ailleurs.

Longueur visée : 250 à 350 mots hors front matter pour un article court. Longueur visée pour un dossier : 800 à 1 200 mots. Il doit apporter des éléments supplémentaires utiles — chronologie détaillée, mécanismes, impacts ou recul — plutôt que d'allonger artificiellement le texte.

## Les faits

- Chaque chiffre, date ou mécanisme technique vient d'une source citée.
- Si une information n'est pas confirmée, on le dit (« selon X », « non confirmé à ce jour »).
- Si l'article est mis à jour après publication, on ajoute une ligne « Mise à jour du JJ/MM : … » en fin d'article.

## Les images

- La couverture `featured.png` est générée par `scripts/covers.py` : fond noir, rubrique en rouge, titre court en blanc, et une ligne grise en dessous. Les couleurs sont celles du logo et sont fixées dans le script.
  ```bash
  pip install cairocffi pyyaml
  python3 scripts/covers.py content/news/mon-article
  ```
  Deux champs du front matter servent à la couverture :
  - `coverTitle` (à remplir) : le titre affiché en grand, 2 à 4 mots. Sans lui, le script prend le titre complet de l'article, trop long pour l'image.
  - `coverKicker` (optionnel) : la ligne grise sous le titre, par exemple l'identifiant CVE. Sans lui, c'est la date.
  Le script garantit que tout le contenu reste dans la zone sûre de l'image (x 200–1000, y 150–480), pour que la couverture s'affiche entière partout (accueil, rubriques, mobile) : s'il affiche un avertissement « tronqué » ou « hors zone sûre » sur stderr, raccourcis `coverTitle` / `coverKicker` et relance-le. Il avertit aussi si les polices Inter Display et DejaVu Sans Mono ne sont pas installées : installe-les avant de générer, sinon cairo les remplace silencieusement par une police par défaut et la couverture sort hors charte.
- Pas d'image générée par IA, pas de logo de marque.
- Dans le corps de l'article : captures ou schémas issus de la source (avec un lien vers elle), ou photos sous licence libre avec leur crédit.

## Le front matter

```yaml
---
title: "Titre factuel, sans emoji"
coverTitle: "Roundcube"
date: 2025-06-05
format: "article"              # "article" ou "dossier"
une: 2025-06-05                # optionnel : jour où l'article prend la une de l'accueil
featured: false                # mise en avant en tête de sa rubrique
featuredOrder: 0               # ordre croissant si featured est actif
tags: ["Roundcube", "CVE"]
summary: "Une ou deux phrases qui donnent l'information, pas une accroche."
coverKicker: "CVE-2025-49113"   # optionnel
authors:
  - "gabin"
---
```

### Formats et mise en avant

- `format: "article"` correspond au format court par défaut. Utiliser `format: "dossier"` uniquement pour un long format qui apporte une vraie analyse.
- `une: AAAA-MM-JJ` place l'article en position principale sur la page d'accueil. L'article dont la date `une` est la plus récente l'emporte ; à date égale, un dossier passe devant un article court. On en choisit un par jour de publication, dossier ou non. Inutile de retirer le champ des anciens articles.
- `featured: true` met un article en avant en tête de sa rubrique (pas sur l'accueil). `featuredOrder` détermine l'ordre de sélection : 1 passe avant 2, etc.
- Les dossiers restent dans leur rubrique (`attaques`, `vulnerabilités`, etc.). La page `/dossiers/` les agrège automatiquement et les listes proposent un filtre par format.
- Ne pas transformer un article court en dossier uniquement pour obtenir un badge ou une meilleure visibilité.

## SEO et partage

- Viser un `title` factuel de 110 caractères maximum. Le titre est repris dans les résultats de recherche et les données structurées.
- `summary` sert à la fois de résumé visible et de meta description : placer l’information essentielle dans les 160 premiers caractères, sans sacrifier la précision pour respecter une limite arbitraire.
- `featured.png` alimente automatiquement Open Graph, Twitter et le schema `Article`. Les pages sans couverture utilisent la carte sociale par défaut.
- `llms.txt`, `llms-full.txt`, le sitemap et les schemas sont générés par Hugo : ne pas modifier les fichiers de `public/` à la main.
