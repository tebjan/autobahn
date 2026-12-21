"""Render the website's social preview from its approved brand assets."""

from pathlib import Path
from io import BytesIO

import fitz
from PIL import Image, ImageDraw, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs" / "assets"
card = Image.new("RGB", (1200, 630), "#F2F1EE")
photo = Image.open(ASSETS / "shared-work.webp").convert("RGB")
photo = ImageOps.fit(photo.crop((450, 190, 1260, 878)), (742, 630), method=Image.Resampling.LANCZOS)
card.paste(photo, (458, 0))

logo_doc = fitz.open(stream=(ASSETS / "autobahn-wordmark.svg").read_bytes(), filetype="svg")
logo_pix = logo_doc[0].get_pixmap(matrix=fitz.Matrix(0.52, 0.52), alpha=True)
logo = Image.open(BytesIO(logo_pix.tobytes("png"))).convert("RGBA")
card.paste(logo, (40, 54), logo)

draw = ImageDraw.Draw(card)
font_path = ASSETS / "fonts" / "dm-sans-600.ttf"
headline = ImageFont.truetype(str(font_path), 58)
descriptor = ImageFont.truetype(str(font_path), 58)
button_font = ImageFont.truetype(str(font_path), 34)
draw.text((40, 165), "Local AI:", font=descriptor, fill="#0D1012")
draw.multiline_text((40, 235), "Your machine.\nYour models.\nNo limits.", font=headline, fill="#0D1012", spacing=8)
draw.rounded_rectangle((664, 449, 1017, 541), radius=10, fill="#8EDBE8")
draw.text((718, 469), "Get Autobahn", font=button_font, fill="#0D1012")
card.save(ASSETS / "social-card.png", optimize=True)
card.save(ASSETS / "social-card.jpg", quality=90, optimize=True, progressive=True, subsampling=0)

icon_doc = fitz.open(stream=(ASSETS / "favicon.svg").read_bytes(), filetype="svg")
for name, size in (("apple-touch-icon.png", 180), ("favicon-32.png", 32), ("icon-192.png", 192), ("icon-512.png", 512)):
    icon_pix = icon_doc[0].get_pixmap(matrix=fitz.Matrix(size / 128, size / 128), alpha=True)
    Image.open(BytesIO(icon_pix.tobytes("png"))).save(ASSETS / name, optimize=True)
