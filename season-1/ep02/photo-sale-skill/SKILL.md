---
name: photo-sale
description: Log a card sale from a photo (or a typed list) plus what it sold for. Finds the card in the user's inventory Google Sheet, marks it sold, and shows cost vs sale and the profit. Also answers "how much did I make today?" from the sheet. Use when the user sends a picture of cards they sold, says "sold X for $Y", or asks about sales or profit.
---

# Photo → sale logged, with real profit

At a show you don't have time to scan. Snap a picture, say what you got, and the sheet does the rest.

**Needs:** the Google Sheets connector, turned on in this chat, and the user's copy of the inventory template (tabs `Inventory`, `Sales`, `Summary`). If the connector's tools aren't available, stop and tell the user to connect Google Sheets in Settings → Connectors and switch it on for this chat. Don't keep the sale only in the chat.

Stop after step 3 and wait for the user to confirm.

## 1. Read the photo and the message
- From the photo: card name, card number (bottom corner, for example `OP05-119` or `123/198`), rarity or version. A label, top loader sticker or QR on the sleeve may have the name and number too.
- From the message: the price for each card, the quantity, and whether a price is **each** or for the **bundle** ("2 for $7"). If it's unclear, ask.
- If the photo shows cards the message doesn't price, ask about them. Don't drop them silently.

## 2. Find each card in Inventory
Read the `Inventory` tab and match on card number first, then name and condition.
- **One match:** use it.
- **Several matches** (same card from different lots, or different conditions): show them with their costs and ask which one sold. If the user doesn't care, use the oldest lot first.
- **No match, or Qty on hand is 0:** say so. Offer to log the sale with a cost the user gives, or with no cost (profit unknown). Never invent a cost.

## 3. Show the math (STOP to confirm)
For each line: card, qty, cost (each × qty), sold for, profit. Then a total:

| Card | Cost | Sold | Profit |
|---|---|---|---|
| Card A | $30.50 | $28.00 | −$2.50 |
| Card B ×2 | $5.40 | $7.00 | +$1.60 |
| **Sale** | **$35.90** | **$35.00** | **−$0.90** |

Call out any card sold below its cost. Ask: "Log this sale?"

## 4. Write to the sheet
Read the header rows first and write by column name.
- **Sales:** one row per card line: Sale ID, Date (today unless told), Item ID, Card, Number, Qty, Sold for (each), Cost (each). Sale total, Cost total and Profit are formulas, so leave them.
  - One Sale ID for everything sold together: `S-YYYYMMDD-N`, where N counts that day's sales.
  - A bundle price gets split across its cards in proportion to their market value, the same way lot costs are split.
- **Inventory:** subtract the quantity sold from Qty on hand on the matched row. Don't delete rows; 0 on hand is the record that it sold.

## 5. Check
Read back the new Sales rows and the changed Inventory rows. Confirm the profit in the sheet matches what you showed.

## Questions about sales
"How much did I make today / this weekend / at the last show?" Read the `Sales` tab (or `Summary` for today) and answer with cards sold, sales total, cost and profit for that period. List the biggest losers if any card sold below cost.
