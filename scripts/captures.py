#!/usr/bin/env python3
"""Produit les captures de sources primaires décrites dans les fichiers captures.yml des articles.

Lancé par le workflow .github/workflows/captures.yml sur chaque pull request : les agents
de rédaction n'ont pas de navigateur, ils décrivent la capture et GitHub la fabrique.

Format de content/<rubrique>/<article>/captures.yml :

    - fichier: avis-cisco.png          # nom de l'image, référencée dans index.md
      url: https://sec.cloudapps.cisco.com/…
      texte: "Summary"                 # la capture commence au premier élément visible qui contient ce texte
      jusqua: "Affected Products"      # facultatif : s'arrête juste avant cet élément (sinon `hauteur` px)
      hauteur: 420                     # facultatif
      masquer: ["#onetrust-banner-sdk"]  # facultatif : sélecteurs CSS à cacher (bandeaux cookies…)
      largeur: 700                     # facultatif
      zoom: 1.35                       # facultatif

Seules les images absentes sont produites : pour refaire une capture, supprimer l'image.
Usage : python3 scripts/captures.py [dossier …]   (par défaut : tout content/)
Code de sortie 1 si au moins une capture a échoué ; les réussies sont quand même écrites.
"""
import asyncio
import sys
from pathlib import Path

import yaml
from playwright.async_api import async_playwright

RACINE = Path(__file__).resolve().parent.parent


def court(chemin):
    try:
        return chemin.resolve().relative_to(RACINE)
    except ValueError:
        return chemin


async def capturer(navigateur, dossier, c):
    sortie = dossier / c["fichier"]
    largeur = int(c.get("largeur", 700))
    page = await navigateur.new_page(viewport={"width": largeur, "height": 1000}, device_scale_factor=2)
    try:
        await page.goto(c["url"], wait_until="load", timeout=45000)
        await page.wait_for_timeout(1500)
        await page.evaluate(
            """([zoom, masques]) => {
                document.body.style.zoom = zoom;
                for (const s of masques) document.querySelectorAll(s).forEach(e => e.style.display = 'none');
            }""",
            [str(c.get("zoom", 1.35)), c.get("masquer") or []],
        )
        debut = page.get_by_text(c["texte"]).locator("visible=true").first
        await debut.scroll_into_view_if_needed(timeout=10000)
        box = await debut.bounding_box()
        y0 = max(0, box["y"] - 12)
        if c.get("jusqua"):
            fin = await page.get_by_text(c["jusqua"]).locator("visible=true").first.bounding_box()
            y1 = fin["y"] - 6
        else:
            y1 = y0 + int(c.get("hauteur", 420))
        if y1 - y0 < 40:
            raise ValueError(f"zone trop petite ({y1 - y0:.0f} px) : vérifier texte et jusqua")
        await page.screenshot(path=str(sortie), clip={"x": 0, "y": y0, "width": largeur, "height": y1 - y0})
        return f"ok      {court(sortie)}"
    finally:
        await page.close()


async def main(dossiers):
    fichiers = []
    for d in dossiers:
        fichiers += sorted(Path(d).rglob("captures.yml"))
    a_faire = []
    for f in fichiers:
        for c in yaml.safe_load(f.read_text(encoding="utf-8")) or []:
            if not (f.parent / c["fichier"]).exists():
                a_faire.append((f.parent, c))
    if not a_faire:
        print("Aucune capture à produire.")
        return 0
    erreurs = 0
    async with async_playwright() as p:
        navigateur = await p.chromium.launch()
        for dossier, c in a_faire:
            try:
                print(await capturer(navigateur, dossier, c))
            except Exception as e:  # une capture ratée ne bloque pas les autres
                erreurs += 1
                print(f"ÉCHEC   {court(dossier / c['fichier'])} ({c['url']}) : {e}")
        await navigateur.close()
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main(sys.argv[1:] or [RACINE / "content"])))
