# Guide d’indexation SEO et agents IA

À suivre après la merge de la PR et le déploiement sur `main`. Les fichiers `public/` sont générés par Hugo : ne les modifie jamais à la main.

## 1. Contrôler la mise en production

Vérifie que le workflow GitHub Actions est vert, puis contrôle les fichiers publics :

```bash
for path in robots.txt sitemap.xml llms.txt llms-full.txt; do
  curl -fsSI "https://laminutecyber.fr/$path" | sed -n '1p'
done
```

Chaque appel doit répondre `200`. Contrôle aussi la redirection HTTPS :

```bash
curl -sSI http://laminutecyber.fr/ | sed -n '1,12p'
```

Le résultat attendu est une redirection `301` ou `308` avec `Location: https://laminutecyber.fr/…`.

## 2. Google Search Console

1. Ouvre [Google Search Console](https://search.google.com/search-console) et ajoute une propriété de type **Préfixe d’URL** pour `https://laminutecyber.fr/`.
2. Valide la propriété avec le compte Google Analytics existant ou avec une balise HTML.
3. Dans **Sitemaps**, soumets `sitemap.xml`. Ne soumets ni `llms.txt` ni `llms-full.txt` : le sitemap XML est le fichier prévu pour les moteurs.
4. Dans **Inspection d’URL**, contrôle l’accueil et un article stratégique, puis utilise **Demander l’indexation** pour ces pages prioritaires. Il n’est pas nécessaire de demander manuellement l’indexation de chaque article.
5. Suis les rapports **Pages** pour les URL indexées et non indexées, **Requêtes** pour les impressions/clics/CTR, et les éventuels rapports d’améliorations liées aux données structurées.

### Si tu choisis la validation par balise HTML

Dans `config/_default/params.toml`, remplace la ligne `verification = { }` par une seule table contenant les valeurs fournies par les consoles :

```toml
[verification]
google = "valeur-du-meta-google"
bing = "valeur-du-meta-bing"
```

Supprime les lignes dont tu ne disposes pas, build, déploie, puis termine la validation dans la console. Ne crée pas de seconde table `[verification]` ailleurs dans le fichier.

## 3. Bing Webmaster Tools

1. Ajoute `https://laminutecyber.fr/` dans [Bing Webmaster Tools](https://www.bing.com/webmasters) et valide le site.
2. Soumets `https://laminutecyber.fr/sitemap.xml`.
3. Contrôle l’indexation et les erreurs d’exploration dans les rapports Bing.
4. IndexNow pourra être automatisé dans un second temps avec une clé dédiée. Ne crée pas de clé ou de secret dans le dépôt sans définir d’abord ce workflow.

## 4. Données structurées

Teste l'accueil et un article public avec [Rich Results Test](https://search.google.com/test/rich-results).

L’audit local vérifie la syntaxe JSON-LD et les champs attendus. Rich Results Test vérifie leur interprétation par Google ; un résultat enrichi n’est néanmoins jamais garanti.

## 5. ChatGPT, Claude, Perplexity et autres agents

Il n’existe pas de console unique de soumission pour tous les agents. Le site autorise les principaux crawlers dans `robots.txt` et expose `llms.txt`, `llms-full.txt`, le RSS et le sitemap.

Après déploiement, laisse au moins 24 à 72 heures aux crawlers, puis distingue deux tests :

- **Accessibilité** : donne l’URL complète d’un article à l’agent et demande-lui de le résumer. Cela prouve seulement que l’agent peut lire la page.
- **Découvrabilité** : sans fournir l’URL, demande par exemple : « Que s’est-il passé lors de l’attaque Collins Aerospace de septembre 2025 ? Cite tes sources. » Recommence avec le titre exact d’un article récent.

Vérifie si la réponse cite `https://laminutecyber.fr/…` et si le lien utilise la bonne URL canonique HTTPS. L’absence de citation après quelques jours ne permet pas, à elle seule, de conclure à un blocage : l’indexation et la sélection des sources restent décidées par chaque fournisseur.

## 6. Mesurer les effets

Après deux à quatre semaines, compare les périodes dans Search Console :

- pages indexées et motifs de non-indexation ;
- requêtes de marque et requêtes thématiques ;
- impressions, clics et CTR sur l’accueil, les rubriques et les articles ;
- trafic entrant dans Google Analytics depuis `chatgpt.com`, `claude.ai` et `perplexity.ai`.

Google Analytics mesure les visites humaines, pas le passage des crawlers. Pour celles-ci, appuie-toi sur Search Console, Bing et les tests de découvrabilité.

## Routine après chaque article

La CI construit le site et exécute `python3 scripts/audit_seo.py public`. Après merge, le nouvel article entre automatiquement dans le RSS, le sitemap et les fichiers `llms`. Inutile de modifier ces fichiers ou de resoumettre le sitemap à chaque publication ; utilise l’inspection d’URL seulement pour une page stratégique ou pour diagnostiquer un problème.
