# How QR price labels work

## The problem
Price stickers go stale. When the market drops, every sticker is wrong, and repricing a whole case by hand takes hours.

## The idea
Don't print the price at all. Print a QR code that opens the card's live market page on TCGplayer. The price is out of sight and out of mind: it's always current, and you never reprice a label.

```
card ──> Shiny scan ──> CSV export ──> Claude skill ──> label PDF ──> thermal printer
                                         │
                       QR = tcgplayer.com/product/<id>
```

## The pieces (use what you already have)
1. **Something that identifies cards and exports a CSV with TCGplayer IDs.** I use Shiny, because I already had a lifetime membership. Any scanner app or spreadsheet that gives you TCGplayer product IDs works.
2. **A Claude skill** ([`shiny-to-qr-labels`](shiny-to-qr-labels/SKILL.md)) that reads the CSV, fills in missing IDs, and builds the label PDF.
3. **A thermal label printer** with 1.25" x 1" labels. I use a Zebra I already owned. See [zebra-label-setup.md](zebra-label-setup.md).

## Why TCGplayer IDs
Every product on TCGplayer has a number, the one in `tcgplayer.com/product/<number>/...`. That number points at one exact printing: set, number and version. Card names alone are ambiguous (regular vs alternate art vs reprint); the ID isn't.

## What customers see
They scan the label with their phone camera and TCGplayer opens on that card, with its market price. You agree on a price from there.

## Limits
- A QR scan needs internet. At a busy show with no signal, nobody can check prices. (That's Episode 4.)
- Making labels with Claude every time uses a lot of tokens for something a normal program could do. (That's Episodes 2 and 3.)
