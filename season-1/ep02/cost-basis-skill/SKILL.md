---
name: cost-basis
description: Work out what each card in a bought lot cost, by splitting the price paid in proportion to market value, then log the cards in the user's inventory Google Sheet. Use when the user says what they paid for a lot, collection or trade-in and gives the cards (a CSV export, a list, or photos).
---

# Lot cost basis → inventory sheet

You paid one price for a pile of cards. This skill gives each card its share of that price, so later sales show real profit.

**Needs:** the Google Sheets connector, turned on in this chat, and the user's copy of the inventory template (tabs `Inventory`, `Lots`, `Sales`, `Summary`). If the connector's tools aren't available, stop and tell the user to connect Google Sheets in Settings → Connectors and switch it on for this chat. Don't build a new sheet instead.

Work through the steps in order. Stop after step 3 and wait for the user to approve.

## 1. Get the inputs
- **What was paid** in total (cash plus the trade value of anything given). Ask if it's missing. Never guess.
- **The cards.** Any of:
  - A CSV export from a scanner app (Shiny, for example: `product_name`, `set_name`, `discriminator` = card number, `rarity`, `quantity`, `value_per_unit`, `tcgplayer_id`, `group_name` = the collection). If the user names a collection, use only those rows. Match names after trimming spaces and lowercasing.
  - A typed list or photos. Read name, set and number, and ask the user for any you can't read.
- **The sheet.** Use the link the user gives, or find it by name with Google Drive. If more than one file matches, ask.
- **A lot name**, such as "12-14 show buy". Suggest one with today's date if they don't give one.

## 2. Market prices
- Use the CSV's market value when it has one.
- Otherwise look up the TCGplayer market price for the exact printing (set, number, version) and give the source.
- If a card has no price you can confirm, ask the user for one. Don't leave it at $0, because a $0 card gets no share of the cost.

## 3. Split the cost (STOP for approval)
- `market_total` = sum of (qty × market each)
- `ratio` = paid ÷ market_total
- `cost each` = market each × ratio, rounded to the cent
- **Make it add up exactly.** Rounding can leave the total a few cents off. Put the difference on the most valuable line so the costs sum to exactly what was paid.

Show the user, readable on a phone:
- Paid, market total and the ratio ("you paid 81% of market")
- A table: card, number, qty, market each, cost each
- The check: "Costs add up to $70.00 ✓"

Flag anything odd: a ratio over 100% (paid above market), or one card that's most of the lot's value. Ask: "Add these to the sheet?"

## 4. Write to the sheet
Read the header row of each tab first, and write by column name, not by position.

- **Lots:** one row with Lot, Date, Paid. Market total, Cost ratio and Cards are formulas, so leave them alone.
- **Inventory:** one row per card line: Item ID, Card, Set, Number, Rarity, Condition (default Near Mint unless told), TCGplayer ID, Qty on hand, Market (each), Cost (each), Lot, Date added.
  - Item IDs continue from the highest one already in the sheet (`I-0001`, `I-0002`, …).
  - If the same card, condition and lot is already there, ask before adding a second row.
- Append below the last filled row. Never overwrite or reorder existing rows.

## 5. Check
Read back the rows you wrote. Confirm the new Inventory costs sum to what was paid, and the Lots row shows the right ratio.

## Finish
Report: lot name, cards added, paid vs market, the ratio, and a link to the sheet.
