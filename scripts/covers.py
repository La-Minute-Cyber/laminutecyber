#!/usr/bin/env python3
"""Génère les couvertures (featured.png) des articles à partir de leur front matter.

Usage :
    pip install cairocffi pyyaml
    python3 scripts/covers.py                 # tous les articles
    python3 scripts/covers.py content/news/X  # un ou plusieurs articles

Champs de front matter utilisés :
    title       : titre de l'article
    coverTitle  : titre court affiché en grand (2 à 4 mots), sinon le titre
    coverKicker : (optionnel) ligne sous le titre (ex. "CVE-2025-49113"),
                  sinon la date

Garanties :
    - le titre est ajusté pour tenir dans la zone sûre ; s'il est trop long
      même à la taille minimale, il est tronqué avec « … » et un avertissement
      est affiché sur stderr (raccourcir coverTitle dans ce cas) ;
    - après dessin, le script vérifie que tout le contenu reste dans la zone
      sûre et avertit sur stderr sinon.
"""
import re
import unicodedata
import sys
from pathlib import Path

import cairocffi as cairo
import yaml

W, H = 1200, 630
MARGIN = 80
# Palette tirée du logo : noir, blanc, rouge #E32526
BG = (0.055, 0.055, 0.06)
INK = (1.0, 1.0, 1.0)
MUTED = (0.62, 0.62, 0.64)
RED = (0.89, 0.145, 0.15)

# Zone sûre : tout le contenu (rubrique, titre, filet, kicker) doit rester
# dans x[SAFE_X0, SAFE_X1] / y[SAFE_Y0, SAFE_Y1]. Contraintes mesurées sur
# le site :
# - accueil : vignette de 300 px de large dont la hauteur suit la hauteur du
#   texte ; assets/css/custom.css l'affiche en `contain` sur un fond de la
#   couleur de BG, donc la couverture y est toujours entière (sans ce
#   correctif, `cover` ne laissait visibles que x[376, 824] sur les lignes
#   les plus hautes, 422 px mesurés à 900 px de large) ;
# - cartes de rubriques (~365x200) et articles liés : recadrage horizontal
#   léger, zone visible >= x[80, 1120] ;
# - listes sur mobile (bandeau pleine largeur x 180 px) : recadrage vertical,
#   zone visible >= y[148, 482].
SAFE_X0, SAFE_X1 = 200, 1000
SAFE_Y0, SAFE_Y1 = 150, 480

# Titre : 2 lignes max de MAX_TITLE_W px, bloc de TITLE_MAX_H px max.
MAX_TITLE_W = 760
TITLE_MAX_SIZE = 110
TITLE_MIN_SIZE = 40
TITLE_MAX_H = 160

RUBRIQUES = {
    "vulnérabilités": "VULNÉRABILITÉ",
    "attaques": "ATTAQUE",
    "news": "ACTU",
    "histoires": "HISTOIRE",
}


def sans_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


RUBRIQUES = {sans_accents(k): v for k, v in RUBRIQUES.items()}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]

TITLE_FONT = "Inter Display"
MONO_FONT = "DejaVu Sans Mono"


def front_matter(md: Path) -> dict:
    text = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def wrap(ctx, text, size, max_w):
    ctx.set_font_size(size)
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if ctx.text_extents(trial)[4] <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def fit_title(ctx, title):
    """Ajuste le titre : retourne (size, lines, texte_affiché, tronqué).

    Plus grande taille pour laquelle le titre tient en 2 lignes de
    MAX_TITLE_W px et TITLE_MAX_H px de haut. Si aucune taille de la plage
    normale ne convient, tronque le titre à TITLE_MIN_SIZE (avec « … »)
    plutôt que de le laisser déborder silencieusement hors de la zone sûre.
    """
    for size in range(TITLE_MAX_SIZE, TITLE_MIN_SIZE, -2):
        lines = wrap(ctx, title, size, MAX_TITLE_W)
        if (len(lines) <= 2
                and all(ctx.text_extents(l)[4] <= MAX_TITLE_W for l in lines)
                and len(lines) * size * 1.05 <= TITLE_MAX_H):
            return size, lines, title, False
    size = TITLE_MIN_SIZE
    words = title.split()
    while words:
        candidate = " ".join(words) + "…"
        lines = wrap(ctx, candidate, size, MAX_TITLE_W)
        if (len(lines) <= 2
                and all(ctx.text_extents(l)[4] <= MAX_TITLE_W for l in lines)):
            return size, lines, candidate, True
        words.pop()
    # Même un seul mot ne tient pas : coupe caractère par caractère.
    candidate = title
    while len(candidate) > 1:
        candidate = candidate[:-1].rstrip()
        trial = candidate + "…"
        lines = wrap(ctx, trial, size, MAX_TITLE_W)
        if (len(lines) <= 2
                and all(ctx.text_extents(l)[4] <= MAX_TITLE_W for l in lines)):
            return size, lines, trial, True
    return size, [""], "…", True


def font_disponible(ctx, family, weight):
    """Vrai si `family` est réellement résolue par cairo.

    Sans la police demandée, cairo la remplace silencieusement par une police
    par défaut : les couvertures sortiraient avec une autre typographie sans
    avertissement. On compare les métriques avec celles d'une famille
    volontairement inexistante (qui tombe sur la police par défaut).
    """
    test = "Hamburgefonstiv 0123"
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(20)
    attendu = ctx.text_extents(test)
    ctx.select_font_face("__famille_inexistante__", cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(20)
    defaut = ctx.text_extents(test)
    return attendu != defaut


def draw(bundle: Path):
    fm = front_matter(bundle / "index.md")
    rubrique = sans_accents(bundle.parent.name)
    label = RUBRIQUES.get(rubrique, rubrique.upper())
    accent = RED
    title = str(fm.get("coverTitle") or fm["title"])
    title = "".join(c for c in title if ord(c) < 0x2600).strip()  # pas d'emoji
    date = fm.get("date")
    kicker = fm.get("coverKicker") or (f"{date.day} {MOIS[date.month - 1]} {date.year}" if date else "")

    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(*BG)
    ctx.paint()

    cx = W / 2
    ink = [W, H, 0, 0]  # boîte englobante de tout ce qui est dessiné

    def track(x0, y0, x1, y1):
        ink[0] = min(ink[0], x0)
        ink[1] = min(ink[1], y0)
        ink[2] = max(ink[2], x1)
        ink[3] = max(ink[3], y1)

    def centered(text, y, size, face, weight, color):
        ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, weight)
        ctx.set_font_size(size)
        ctx.set_source_rgb(*color)
        xb, yb, tw, th, _, _ = ctx.text_extents(text)
        x = cx - tw / 2 - xb
        ctx.move_to(x, y)
        ctx.show_text(text)
        track(x + xb, y + yb, x + xb + tw, y + yb + th)

    # Rubrique
    centered(label, 200, 24, MONO_FONT, cairo.FONT_WEIGHT_BOLD, accent)

    # Titre court : ajusté pour tenir dans la zone sûre (voir fit_title)
    ctx.select_font_face(TITLE_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    size, lines, shown_title, truncated = fit_title(ctx, title)
    if truncated:
        print(f"ATTENTION {bundle} : coverTitle trop long pour la zone sûre, "
              f"tronqué en « {shown_title} ». Raccourcis coverTitle dans le "
              f"front matter puis relance le script.", file=sys.stderr)
    line_h = size * 1.05
    block = line_h * len(lines)
    y = 305 - block / 2 + size * 0.78
    for line in lines:
        centered(line, y, size, TITLE_FONT, cairo.FONT_WEIGHT_BOLD, INK)
        y += line_h

    # Filet d'accent + étiquette + signature
    ctx.set_source_rgb(*accent)
    ctx.rectangle(cx - 40, 400, 80, 4)
    ctx.fill()
    track(cx - 40, 400, cx + 40, 404)
    centered(str(kicker), 440, 22, MONO_FONT, cairo.FONT_WEIGHT_NORMAL, MUTED)

    if (ink[0] < SAFE_X0 or ink[2] > SAFE_X1
            or ink[1] < SAFE_Y0 or ink[3] > SAFE_Y1):
        print(f"ATTENTION {bundle} : contenu hors zone sûre "
              f"(x[{ink[0]:.0f},{ink[2]:.0f}] y[{ink[1]:.0f},{ink[3]:.0f}] "
              f"au lieu de x[{SAFE_X0},{SAFE_X1}] y[{SAFE_Y0},{SAFE_Y1}])",
              file=sys.stderr)

    for old in bundle.glob("*featured*"):
        old.unlink()
    surf.write_to_png(str(bundle / "featured.png"))


def main(args):
    root = Path(__file__).resolve().parent.parent / "content"
    bundles = [Path(a) for a in args] or sorted(p.parent for p in root.glob("*/*/index.md"))
    # Avertit si les polices manquent : cairo les remplacerait silencieusement
    # par une police par défaut (couvertures hors charte).
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10))
    for family, weight in ((TITLE_FONT, cairo.FONT_WEIGHT_BOLD),
                           (MONO_FONT, cairo.FONT_WEIGHT_NORMAL),
                           (MONO_FONT, cairo.FONT_WEIGHT_BOLD)):
        if not font_disponible(ctx, family, weight):
            print(f"ATTENTION : la police « {family} » est introuvable, cairo la "
                  f"remplacera par une police par défaut. Installe-la puis "
                  f"relance le script.", file=sys.stderr)
    for b in bundles:
        draw(b)
        print("ok", b)


if __name__ == "__main__":
    main(sys.argv[1:])
