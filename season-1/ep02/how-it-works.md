# How the sheet + skills work

## The problem
You come home from a show with cash and no idea how much of it was profit. You bought most of your cards in lots, so you never knew what any single card cost. With no cost, there's no profit.

## The idea
Give every card a cost the moment it comes in, and record every sale against that cost.

```
buy a lot ──> cost-basis skill ──> Inventory + Lots tabs
                                        │
sell a card ──> photo-sale skill ──> Sales tab ──> "how much did I make today?"
```

## The math: split by market value
You paid $70 for four cards worth $86.14 on the market, which is 81% of market. So each card costs 81% of its own market price:

| Card | Market | × 81% = Cost |
|---|---|---|
| Card A | $40.00 | $32.50 |
| Card B | $25.00 | $20.32 |
| Card C | $14.14 | $11.49 |
| Card D | $7.00 | $5.69 |
| **Total** | **$86.14** | **$70.00** |

Rounding can leave the total a cent or two off. The skill puts the difference on the most valuable card so the total is always exactly what you paid.

Why not split it evenly ($17.50 each)? Then selling the $40 card for $40 looks like a $22.50 profit, and selling the $7 card for $7 looks like a $10.50 loss. Really, both sold at market and earned the same share.

## The sale
Snap a photo of what sold and say the price. The skill finds the card in your Inventory tab, takes its cost, and shows you the profit before it logs anything. That's how I found out I'd sold a card $2.50 under what I paid.

## Why Google Sheets
It's free, you already know it, and you can fix anything by hand. Claude reads and writes it through the Google Sheets connector.

## Limits
- Every add, sale and question goes through Claude, which uses a lot of your usage on simple jobs. (That's Episode 3.)
- It needs signal. Claude and Google Sheets are both online. (That's Episode 4.)
- One person at a time. Two chats writing the same sheet at once can collide.
