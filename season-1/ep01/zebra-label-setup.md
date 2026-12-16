# Thermal printer setup for 1.25" x 1" labels

These notes are for a Zebra desktop printer (I use a ZD420 with Wi-Fi and Bluetooth; the current model is the ZD421), but any thermal label printer that can print a PDF works.

## Labels
- **Size:** 1.25" wide x 1" tall (32 x 25 mm). Small enough to stick on a top loader or penny sleeve without covering the card.
- **Type:** direct thermal (no ribbon). They fade after a year or two in sunlight, which is fine for price labels.
- **Gap:** use die-cut labels with a gap between them, so the printer can find the edge of each label.

## One-time printer setup
1. Load the labels and run the printer's **media calibration** (on most Zebras: hold the feed button until it flashes, then let go). It feeds a few labels and learns where each one starts.
2. In the printer driver or app, set the label size to **1.25 x 1.00 in**, portrait or landscape to match the PDF.
3. Darkness: start in the middle. If QR codes don't scan, go darker; if they smear, go lighter.

## Printing
- Print the PDF at **100% scale** with **"Fit to page" turned off**. Scaling shrinks the QR code and can push text off the label.
- Phone print dialogs often force portrait. If labels come out sideways, make the PDF with `--rotate`.
- Print **one test label** first.

## If the label prints off-centre
Every printer is a little different. If text is cut off on one side:
- Re-run the calibration first.
- Then nudge the layout: `make_labels.py --nudge-x 1.5 --nudge-y 1` moves everything 1.5 points right and 1 point up (72 points = 1 inch).
- Keep important things away from the bottom 2 mm. Many printers drift slightly low.

## Check the QR codes
Scan a few labels with a phone before printing a big batch. If they don't scan:
- go darker
- make sure "fit to page" is off
- clean the print head (an alcohol wipe, with the printer off)
