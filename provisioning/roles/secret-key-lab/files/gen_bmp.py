#!/usr/bin/env python3
"""Task 3 - genere pic_original.bmp (BMP 24 bits, en-tete de 54 octets)
contenant le flag ecrit en gros caracteres noirs sur fond blanc.

En mode ECB, les blocs identiques restent identiques : le texte reste
lisible dans l'image chiffree. En mode CBC, l'image devient du bruit.

usage: gen_bmp.py <flag> <fichier_sortie.bmp>
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONTS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
]


def main():
    flag, out = sys.argv[1], sys.argv[2]
    font = None
    for p in FONTS:
        try:
            font = ImageFont.truetype(p, 150)
            break
        except OSError:
            pass
    if font is None:
        raise SystemExit("police DejaVu Sans Mono introuvable")
    w = (int(font.getlength(flag)) + 80) // 4 * 4   # largeur multiple de 4
    h = 260
    img = Image.new("1", (w, h), 1)                  # noir/blanc pur
    ImageDraw.Draw(img).text((40, 30), flag, font=font, fill=0)
    img.convert("RGB").save(out, format="BMP")


if __name__ == "__main__":
    main()
