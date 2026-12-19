<div align="center">
  <img src="assets/img/logo/icon.png" width="160"/>
  <h1>La Minute Cyber</h1>
  <p>L'actualité cybersécurité, en articles courts et dossiers sourcés.</p>
  <a href="https://laminutecyber.fr">laminutecyber.fr</a>
</div>

## Le projet

[La Minute Cyber](https://laminutecyber.fr) publie des articles courts et des dossiers sur l'actualité de la cybersécurité : vulnérabilités, attaques, réglementation et histoires marquantes. Les articles courts vont à l'essentiel ; les dossiers approfondissent les sujets avec des chronologies, des analyses et des sources vérifiables.

Le site est construit avec [Hugo](https://gohugo.io) et le thème [Blowfish](https://blowfish.page/), et publié sur GitHub Pages.

## Lancer le site en local

```bash
git clone --recurse-submodules https://github.com/La-Minute-Cyber/laminutecyber.git
cd laminutecyber
hugo server -D
```

Il faut la version *extended* de Hugo. Le site est ensuite accessible sur http://localhost:1313.

## Vérifier le build et le SEO

```bash
hugo --minify
python3 scripts/audit_seo.py public
```

L’audit vérifie notamment les canoniques, meta descriptions, données structurées, le sitemap, les flux RSS, `robots.txt`, `llms.txt` et `llms-full.txt`. Il est aussi exécuté par la CI avant tout déploiement.

Pour les actions à mener après une mise en production, suis le [guide d’indexation SEO et agents IA](docs/seo-indexation.md).

## Écrire un article

Les articles sont rangés par rubrique dans `content/` (`news`, `vulnerabilités`, `attaques`, `histoires`), un dossier par article avec un fichier `index.md` et son image de couverture :

```bash
hugo new content/news/mon-article/index.md
python3 scripts/covers.py content/news/mon-article
```

Avant d'écrire, lisez [CONTRIBUTING.md](CONTRIBUTING.md) : ton, structure, sources et images.

## Équipe

- [Gabin Fouquet](https://github.com/GabinFqt)
- [Lucas Thietart](https://github.com/LucasThTrT)

Les contributions sont bienvenues : corrections, propositions d'articles, améliorations du site. Forkez le dépôt, créez une branche et ouvrez une pull request.

## Licence

MIT, voir [LICENSE](LICENSE).
