# /// script
# requires-python = ">=3.11"
# dependencies = ["opencv-python-headless", "numpy"]
# ///
"""Détoure un personnage dessiné sur fond uni et lui pose un liseré de papier découpé.

Usage : uv run detourer.py image.png dossier_sortie [hauteur] [noms] [lissage]

  noms     noms séparés par des virgules : l'image est alors une planche de N figures
           sur une rangée, découpée puis détourée figure par figure
  lissage  largeur en pixels du lissage qui regroupe les colonnes occupées d'une
           planche (par défaut 1/160 de la largeur, 8 au minimum)

La couleur du fond uni est lue dans le coin de l'image. Pour une image seule, le
fond relié aux bords devient transparent ; les zones de même couleur enfermées
dans le sujet (boutons, yeux) sont gardées. Pour une planche, tout ce qui a la
couleur du fond est retiré, même enfermé. Deux sorties par image :
  nom_net.png      liseré blanc régulier (variante « propre »)
  nom_ciseaux.png  liseré blanc à pans coupés, comme aux ciseaux (variante « bricolée »)
"""
import argparse
from pathlib import Path

import cv2
import numpy as np


def lire_image(chemin: Path):
    img = cv2.imdecode(np.frombuffer(chemin.read_bytes(), dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None or min(img.shape[:2]) < 40:
        raise ValueError("Image illisible ou trop petite (minimum 40 pixels par côté).")
    return img


def detourer(chemin: Path, sortie: Path, hauteur: int = 1000, chroma: bool = False, img=None, nom: str | None = None) -> None:
    nom = nom or chemin.stem
    if img is None:
        img = lire_image(chemin)
    h, w = img.shape[:2]
    img = cv2.resize(img, (round(w * hauteur / h), hauteur), interpolation=cv2.INTER_AREA)
    marge = 60
    # La couleur du fond est lue dans un coin (les images ont un fond crème, pas blanc).
    ref = np.median(img[8:40, 8:40].reshape(-1, 3), axis=0)
    img = cv2.copyMakeBorder(img, marge, marge, marge, marge, cv2.BORDER_CONSTANT, value=tuple(float(v) for v in ref))
    h, w = img.shape[:2]

    ecart = np.abs(img.astype(np.float32) - ref).max(axis=2)
    blanc = (ecart < (70 if chroma else 26)).astype(np.uint8)
    if chroma:
        # Fond de couleur vive : tout ce qui a cette couleur est du fond, même enfermé entre un bras et le corps.
        fond = blanc == 1
    else:
        _, etiquettes = cv2.connectedComponents(blanc, connectivity=4)
        bords = np.unique(np.concatenate([etiquettes[0], etiquettes[-1], etiquettes[:, 0], etiquettes[:, -1]]))
        fond = np.isin(etiquettes, bords[bords != 0]) & (blanc == 1)
    sujet = (~fond).astype(np.uint8) * 255
    sujet = cv2.morphologyEx(sujet, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    if chroma:
        sujet = cv2.erode(sujet, np.ones((3, 3), np.uint8), iterations=2)

    # On ne garde que les grands morceaux (pas les poussières de compression).
    n, lab, stats, _ = cv2.connectedComponentsWithStats(sujet)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] < 400:
            sujet[lab == i] = 0

    rayon = 22
    noyau = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rayon + 1, 2 * rayon + 1))
    papier_net = cv2.dilate(sujet, noyau)
    papier_net = cv2.GaussianBlur(papier_net, (0, 0), 1.2)

    contours, _ = cv2.findContours(cv2.dilate(sujet, noyau), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    papier_ciseaux = np.zeros_like(sujet)
    for c in contours:
        poly = cv2.approxPolyDP(cv2.convexHull(c) if len(c) < 40 else c, 14, True)
        cv2.fillPoly(papier_ciseaux, [poly], 255)
    papier_ciseaux = cv2.bitwise_or(papier_ciseaux, cv2.dilate(sujet, np.ones((9, 9), np.uint8)))
    papier_ciseaux = cv2.GaussianBlur(papier_ciseaux, (0, 0), 0.8)

    alpha_sujet = cv2.GaussianBlur(sujet, (0, 0), 0.8).astype(np.float32)[..., None] / 255
    for variante, papier, teinte in (("net", papier_net, (255, 255, 255)), ("ciseaux", papier_ciseaux, (236, 244, 250))):
        couleur = np.full_like(img, teinte, dtype=np.uint8).astype(np.float32)
        rgb = img.astype(np.float32) * alpha_sujet + couleur * (1 - alpha_sujet)
        rgba = np.dstack([rgb.astype(np.uint8), papier])
        ys, xs = np.where(papier > 8)
        if not len(xs):
            raise ValueError("Aucun sujet détecté : vérifiez le fond et le contraste de l’image.")
        rgba = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        ok, donnees = cv2.imencode(".png", rgba)
        if not ok:
            raise ValueError("Impossible d’encoder l’image PNG.")
        (sortie / f"{nom}_{variante}.png").write_bytes(donnees.tobytes())


def decouper_planche(chemin: Path, sortie: Path, noms: list[str], hauteur: int, lissage: int | None = None) -> None:
    """Planche de N figures sur une rangée, fond de couleur vive : repère les N plus larges
    bandes verticales occupées et détoure chacune."""
    img = lire_image(chemin)
    ref = np.median(img[8:40, 8:40].reshape(-1, 3), axis=0)
    occupe = (np.abs(img.astype(np.float32) - ref).max(axis=2) >= 70).sum(axis=0) > img.shape[0] // 40
    occupe = np.convolve(occupe, np.ones(min(lissage or max(8, img.shape[1] // 160), img.shape[1])), mode="same") > 0
    bandes, debut = [], None
    for x, o in enumerate(list(occupe) + [False]):
        if o and debut is None:
            debut = x
        elif not o and debut is not None:
            bandes.append((debut, x))
            debut = None
    bandes = sorted(sorted(bandes, key=lambda b: b[0] - b[1])[: len(noms)])
    if len(bandes) != len(noms):
        raise ValueError(f"{len(bandes)} figures détectées pour {len(noms)} noms. Ajustez la planche ou le lissage.")
    fond = np.full((img.shape[0], 1, 3), ref, dtype=np.uint8)
    for (a, b), nom in zip(bandes, noms):
        cellule = np.hstack([np.repeat(fond, 60, axis=1), img[:, a:b], np.repeat(fond, 60, axis=1)])
        ys = np.where((np.abs(cellule.astype(np.float32) - ref).max(axis=2) >= 70).any(axis=1))[0]
        cellule = cellule[max(0, ys.min() - 60): ys.max() + 60]
        detourer(chemin, sortie, hauteur, chroma=True, img=cellule, nom=nom)
        print("ok", nom)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("dossier", type=Path)
    parser.add_argument("hauteur", type=int, nargs="?", default=1000)
    parser.add_argument("noms", nargs="?", help="Noms séparés par des virgules pour une planche de figures")
    parser.add_argument("lissage", type=int, nargs="?")
    args = parser.parse_args()
    if args.hauteur < 40 or (args.lissage is not None and args.lissage < 1):
        parser.error("La hauteur doit être au moins 40 et le lissage positif.")
    noms = args.noms.split(",") if args.noms else None
    if noms and (len(set(noms)) != len(noms) or any(not n or n in (".", "..") or any(c in n for c in '/\\:*?"<>|') for n in noms)):
        parser.error("Les noms doivent être distincts, sans séparateur de chemin ni caractère réservé.")
    try:
        args.dossier.mkdir(parents=True, exist_ok=True)
        if noms:
            decouper_planche(args.source, args.dossier, noms, args.hauteur, args.lissage)
        else:
            detourer(args.source, args.dossier, args.hauteur)
            print("ok", args.source.name)
    except (OSError, ValueError, cv2.error) as erreur:
        parser.exit(1, f"Erreur : {erreur}\n")
