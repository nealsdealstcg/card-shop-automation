---
name: shiny-to-qr-labels
description: Turn a Shiny (getshiny.io) CSV export into 1.25" x 1" QR price labels. Each QR opens the card's TCGplayer page, so the price is always current. Use when the user attaches a Shiny CSV and asks for labels for a collection.
---

# Shiny CSV → QR price labels

Every label's QR code opens `https://www.tcgplayer.com/product/<tcgplayer_id>`. A customer (or you) scans it and sees today's market price. When the market moves, nothing needs to be reprinted.

Work through the steps in order. Stop after step 3 and wait for the user to approve the list.

## 1. Pick the collection
- Shiny's CSV has these columns, among others: `product_name`, `set_name`, `discriminator` (card number), `rarity`, `quantity`, `value_per_unit`, `group_name` (the Shiny collection), `tcgplayer_id`, `date_added`.
- If the user names a collection, use it. "The newest one" means the `group_name` with the latest `date_added`.
- Match `group_name` after trimming spaces and lowercasing. Shiny names often end in a space.
- Work on a copy of the file. Never change the upload.
- **Optional price cutoff:** if the user asks, skip cards under a price (for example cards going in a $1 binder). Report how many were skipped.

## 2. Fill in missing TCGplayer IDs
Some rows have an empty `tcgplayer_id`.
- **First look for the same card elsewhere in the CSV.** Another row with the same name and number often has the ID.
- **Then search the web.** A result URL like `tcgplayer.com/product/NNNNNN/...` gives the ID directly. Sites that show TCGplayer data (price trackers, shop pages) often include the ID in links or image names.
- **Name differences to expect:** Shiny's "(Parallel)" is TCGplayer's "(Alternate Art)". Reprints may sit in a different set on TCGplayer.
- **Language check:** Shiny sometimes matches a card to the Japanese version. Warning signs: unusual set names, or a value far below the English market. Flag these for the user to double-check.
- **Never guess an ID.** If you can't confirm one, put the card on a "hand label" list.

## 3. Review list — STOP for approval
Show the user:
- how many cards are ready and how many need hand labels
- the hand-label list at the top
- a table of ready cards: name, set · number · rarity, qty, value, and a clickable TCGplayer link. Mark the IDs you found yourself so the user checks those first.

Make it readable on a phone. Ask:
1. Do the links look right?
2. One label per physical card (use quantity), or one per line?

## 4. Make the label PDF
Run `scripts/make_labels.py`:

```
python scripts/make_labels.py export.csv --collection "my new lot" --per-card --out labels.pdf
```

It makes one 1.25" x 1" label per page, sorted in scan order (oldest `date_added` first), so the labels come out in the same order as the stack of cards you scanned.

Each label has:
- the card name across the top (up to 2 lines, "(Alternate Art)" shortened to "AA")
- the QR code on the left
- the card number, rarity and condition on the right
- an optional logo or shop name along the bottom (`--shop "Your Shop"`)

Options:
- `--nudge-x` / `--nudge-y` (points) shift everything if your printer prints off-centre. Most thermal printers need a small nudge; print one test label first.
- `--rotate` puts each label on a portrait page, for phone print dialogs that insist on portrait.

## 5. Check before sending
- Open the PDF and look at a few labels.
- Scan two or three QR codes with a phone. Each should open the right card.
- Tell the user to print at 100% scale with "fit to page" off.

## Finish
Report: labels made, the hand-label list, and any IDs to double-check.
