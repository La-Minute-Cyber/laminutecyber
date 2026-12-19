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
"""
import re
import unicodedata
import sys
from pathlib import Path

import cairocffi as cairo
import yaml

W, H = 1200, 630
MARGIN = 80
PAPER = (0.957, 0.945, 0.918)
INK = (0.08, 0.08, 0.09)
MUTED = (0.42, 0.42, 0.44)
RED = (0.89, 0.145, 0.15)

RUBRIQUES = {k: v for k, v in {
    "vulnérabilités": ("VULNÉRABILITÉ", RED),
    "attaques": ("ATTAQUE", (0.80, 0.33, 0.05)),
    "news": ("ACTU", (0.11, 0.31, 0.85)),
    "histoires": ("HISTOIRE", (0.06, 0.46, 0.43)),
}.items()}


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


def draw(bundle: Path):
    fm = front_matter(bundle / "index.md")
    rubrique = sans_accents(bundle.parent.name)
    label, accent = RUBRIQUES.get(rubrique, (rubrique.upper(), INK))
    title = str(fm.get("coverTitle") or fm["title"])
    title = "".join(c for c in title if ord(c) < 0x2600).strip()  # pas d'emoji
    date = fm.get("date")
    kicker = fm.get("coverKicker") or (f"{date.day} {MOIS[date.month - 1]} {date.year}" if date else "")

    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(*PAPER)
    ctx.paint()

    # Le thème recadre l'image : vignette ~1,3:1 sur l'accueil, bandeau ~3,5:1
    # en tête d'article. Tout le contenu reste dans la zone visible des deux :
    # x de 200 à 1000, y de 150 à 480.
    cx = W / 2

    def centered(text, y, size, face, weight, color):
        ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, weight)
        ctx.set_font_size(size)
        ctx.set_source_rgb(*color)
        xb, _, tw, _, _, _ = ctx.text_extents(text)
        ctx.move_to(cx - tw / 2 - xb, y)
        ctx.show_text(text)

    # Fines lignes de grille, pour donner de la texture sans illustration
    ctx.set_source_rgba(*INK, 0.05)
    ctx.set_line_width(1)
    for x in range(0, W, 40):
        ctx.move_to(x + 0.5, 0); ctx.line_to(x + 0.5, H)
    for y in range(0, H, 40):
        ctx.move_to(0, y + 0.5); ctx.line_to(W, y + 0.5)
    ctx.stroke()

    # Rubrique
    centered(label, 200, 24, MONO_FONT, cairo.FONT_WEIGHT_BOLD, accent)

    # Titre court : la plus grande taille qui tient en 2 lignes de 760 px
    ctx.select_font_face(TITLE_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for size in range(110, 40, -2):
        lines = wrap(ctx, title, size, 760)
        fits = all(ctx.text_extents(l)[4] <= 760 for l in lines)
        if len(lines) <= 2 and fits and len(lines) * size * 1.05 <= 160:
            break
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
    centered(str(kicker), 440, 22, MONO_FONT, cairo.FONT_WEIGHT_NORMAL, MUTED)
    for old in bundle.glob("*featured*"):
        old.unlink()
    surf.write_to_png(str(bundle / "featured.png"))


def main(args):
    root = Path(__file__).resolve().parent.parent / "content"
    bundles = [Path(a) for a in args] or sorted(p.parent for p in root.glob("*/*/index.md"))
    for b in bundles:
        draw(b)
        print("ok", b)


if __name__ == "__main__":
    main(sys.argv[1:])
