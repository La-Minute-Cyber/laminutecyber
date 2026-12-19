# Écrire pour La Minute Cyber

Un article se lit en une à deux minutes. Il explique ce qui s'est passé, pourquoi ça compte et quoi faire, à partir de sources qu'on peut vérifier.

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

Longueur visée : 250 à 350 mots hors front matter.

## Les faits

- Chaque chiffre, date ou mécanisme technique vient d'une source citée.
- Si une information n'est pas confirmée, on le dit (« selon X », « non confirmé à ce jour »).
- Si l'article est mis à jour après publication, on ajoute une ligne « Mise à jour du JJ/MM : … » en fin d'article.

## Les images

- La couverture `featured.png` est générée par `scripts/covers.py` à partir du titre et de la rubrique :
  ```bash
  pip install cairocffi pyyaml
  python3 scripts/covers.py content/news/mon-article
  ```
  Champs optionnels : `coverTitle` (titre plus court pour l'image) et `coverKicker` (étiquette en haut à droite, par exemple l'identifiant CVE).
- Pas d'image générée par IA, pas de logo de marque.
- Dans le corps de l'article : captures ou schémas issus de la source (avec un lien vers elle), ou photos sous licence libre avec leur crédit.

## Le front matter

```yaml
---
title: "Titre factuel, sans emoji"
date: 2025-06-05
tags: ["Roundcube", "CVE"]
summary: "Une ou deux phrases qui donnent l'information, pas une accroche."
coverKicker: "CVE-2025-49113"   # optionnel
authors:
  - "gabin"
---
```
