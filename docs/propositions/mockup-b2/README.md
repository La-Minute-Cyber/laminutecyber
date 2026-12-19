# Maquette B2 — mise en avant des dossiers

**Statut : proposition visuelle, hors production.** Cette maquette ne modifie aucun template Hugo ni aucune feuille de style du site.

## Principe retenu

- **Landing B2** : un grand dossier à gauche et les dernières news à droite.
- **Format permanent** : badge `Dossier` et temps de lecture.
- **Sélection temporaire** : badge `À la une`, indépendant du format.
- **Listes** : filtres `Tout / Dossiers / Actualité`, carte éditoriale au-dessus des années et cartes longues sur deux colonnes sur desktop.
- **Mobile** : empilement vertical, filtres à défilement horizontal et cartes pleine largeur.

## Ouvrir la maquette

Ouvrir `index.html` dans un navigateur. Les quatre vues sont accessibles depuis la navigation supérieure.

Les filtres des listes desktop et mobile sont interactifs. Les autres liens sont neutralisés : il s’agit uniquement d’une démonstration visuelle.

Pour afficher une vue isolée :

- `index.html?view=landing-desktop`
- `index.html?view=landing-mobile`
- `index.html?view=list-desktop`
- `index.html?view=list-mobile`

Ajouter `&shot=1` supprime les habillages de la planche pour les captures. Sur une vue de liste, `&filter=dossier` ou `&filter=news` active directement le filtre correspondant.

## Captures

Les captures PNG sont dans `screenshots/` :

- `landing-desktop.png`
- `landing-mobile.png`
- `list-desktop.png`
- `list-mobile.png`

## Réserves

Les articles et couvertures sont repris du site pour donner du réalisme à la maquette. Les durées de lecture longues, les résumés de dossiers et les sélections éditoriales sont fictifs. Les couleurs reprennent le scheme Ocean de Blowfish, mais la maquette reste une proposition à valider avant intégration.
