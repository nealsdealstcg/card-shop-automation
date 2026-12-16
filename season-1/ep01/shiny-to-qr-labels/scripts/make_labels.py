"""Make 1.25" x 1" QR price labels from a Shiny CSV export.

Each QR opens https://www.tcgplayer.com/product/<tcgplayer_id>, so the price a customer sees is always today's.

    pip install qrcode reportlab
    python make_labels.py export.csv --collection "my new lot" --per-card --shop "Your Shop" --out labels.pdf

Rows with no tcgplayer_id are skipped and listed at the end (hand-label those).
"""
import argparse
import csv
import re
import sys

import qrcode
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

W, H = 90, 72  # 1.25" x 1" in points

RARITY = {
    "secret rare": "SEC", "super rare": "SR", "rare": "R", "uncommon": "UC", "common": "C", "leader": "L",
    "treasure rare": "TR", "special card": "SP", "promo": "P", "holo rare": "Holo", "ultra rare": "UR",
    "illustration rare": "IR", "special illustration rare": "SIR", "hyper rare": "HR", "double rare": "RR",
}


def short_name(name):
    return re.sub(r"\s*\((Alternate Art|Parallel)\)", " AA", name).strip()


def rarity_abbr(r):
    r = (r or "").strip()
    return RARITY.get(r.lower(), r[:10])


def wrap(c, text, font, size, width, max_lines=2):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if c.stringWidth(trial, font, size) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while c.stringWidth(lines[-1] + "…", font, size) > width and lines[-1]:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "…"
    return lines


def qr_image(url):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, box_size=10)
    q.add_data(url)
    q.make(fit=True)
    return ImageReader(q.make_image(fill_color="black", back_color="white").get_image())


def draw_label(c, row, shop, nudge_x, nudge_y):
    c.saveState()
    c.translate(W * 0.025 + nudge_x, H * 0.025 + nudge_y)
    c.scale(0.95, 0.95)
    url = f"https://www.tcgplayer.com/product/{row['tcgplayer_id']}"
    c.drawImage(qr_image(url), 2, 14, 38, 38)  # QR first, so text never sits under it
    c.setFont("Helvetica-Bold", 6.2)
    for i, line in enumerate(wrap(c, short_name(row["product_name"]), "Helvetica-Bold", 6.2, W - 6)):
        c.drawString(3, H - 8 - i * 7, line)
    c.setFont("Helvetica-Bold", 6.5)
    c.drawString(43, 42, (row.get("discriminator") or "")[:14])
    c.setFont("Helvetica", 6.2)
    c.drawString(43, 33, rarity_abbr(row.get("rarity")))
    c.drawString(43, 25, row.get("condition") or "NM")
    if shop:
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(W / 2, 5, shop[:22])
    c.restoreState()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--collection", help="Shiny group_name (default: the newest collection)")
    ap.add_argument("--per-card", action="store_true", help="one label per physical card (uses quantity)")
    ap.add_argument("--min-price", type=float, default=0, help="skip cards worth less than this")
    ap.add_argument("--shop", default="", help="text along the bottom of each label")
    ap.add_argument("--nudge-x", type=float, default=0, help="shift right, in points")
    ap.add_argument("--nudge-y", type=float, default=0, help="shift up, in points")
    ap.add_argument("--rotate", action="store_true", help="put each label on a portrait page")
    ap.add_argument("--out", default="labels.pdf")
    a = ap.parse_args()

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    norm = lambda s: (s or "").strip().lower()
    group = norm(a.collection) if a.collection else norm(max(rows, key=lambda r: r.get("date_added", ""))["group_name"])
    rows = [r for r in rows if norm(r.get("group_name")) == group]
    if not rows:
        sys.exit(f"No rows in collection '{group}'.")

    rows.sort(key=lambda r: r.get("date_added", ""))  # scan order, oldest first
    ready, hand, cheap = [], [], 0
    for r in rows:
        try:
            price = float(r.get("value_per_unit") or 0)
        except ValueError:
            price = 0
        if a.min_price and price < a.min_price:
            cheap += 1
            continue
        if not (r.get("tcgplayer_id") or "").strip() or r["tcgplayer_id"].strip().lower() == "null":
            hand.append(r)
            continue
        r["tcgplayer_id"] = r["tcgplayer_id"].strip().split(".")[0]
        n = int(float(r.get("quantity") or 1)) if a.per_card else 1
        ready += [r] * max(1, n)

    size = (H, W) if a.rotate else (W, H)
    c = canvas.Canvas(a.out, pagesize=size)
    for r in ready:
        if a.rotate:
            c.translate(H, 0)
            c.rotate(90)
        draw_label(c, r, a.shop, a.nudge_x, a.nudge_y)
        c.showPage()
    c.save()

    print(f"{len(ready)} labels -> {a.out}  (collection: {group})")
    if cheap:
        print(f"{cheap} cards under ${a.min_price:.2f} skipped")
    if hand:
        print(f"{len(hand)} need a hand label (no TCGplayer ID):")
        for r in hand:
            print(f"  - {r['product_name']} {r.get('discriminator', '')}")


if __name__ == "__main__":
    main()
