# Episode 2: What am I actually making?

**Follow along:**
<p>
  <a href="https://www.youtube.com/@NealsDealsTCG"><img src="https://cdn.simpleicons.org/youtube/FF0000" width="20" height="20" alt="YouTube"></a> <a href="https://www.youtube.com/@NealsDealsTCG">@NealsDealsTCG</a> &nbsp;·&nbsp;
  <a href="https://www.instagram.com/nealsdealstcg/"><img src="https://cdn.simpleicons.org/instagram/E4405F" width="20" height="20" alt="Instagram"></a> <a href="https://www.instagram.com/nealsdealstcg/">@nealsdealstcg</a> &nbsp;·&nbsp;
  <a href="https://www.tiktok.com/@nealsdealstcg"><img src="https://cdn.simpleicons.org/tiktok/000000/ffffff" width="20" height="20" alt="TikTok"></a> <a href="https://www.tiktok.com/@nealsdealstcg">@nealsdealstcg</a>
</p>

**[▶ Watch Episode 2 on YouTube](https://youtube.com/shorts/SU11cj_p8wg?si=bWOdqjJ37JqLxVmX)**

A Google Sheet and two Claude skills that tell you what each card cost you and what you actually made when you sold it. No app, no subscription.

| File | What it is |
|---|---|
| [inventory-sheet-template.xlsx](inventory-sheet-template.xlsx) | Blank sheet with Inventory, Sales, Lots and Summary tabs (plus a Read me). Import it into Google Sheets |
| [cost-basis-skill/](cost-basis-skill) | Claude skill: you paid $X for a lot, and it works out each card's cost and logs the cards in the sheet |
| [photo-sale-skill/](photo-sale-skill) | Claude skill: send a photo and what you sold it for, and it marks the card sold and shows the profit |
| [how-it-works.md](how-it-works.md) | The idea, the math, and the limits |

## Before you start (do these first)

The skills read and write your Google Sheet, so Claude needs access to it. Set these up **before** you add the skills:

1. **A Claude plan that has connectors and skills.** On a free plan you may not see them; Pro or higher has both.
2. **Your own copy of the sheet.** In Google Drive, choose **New → File upload**, pick `inventory-sheet-template.xlsx`, open it, and choose **File → Save as Google Sheets**. Use that Google Sheets copy, not the .xlsx.
3. **The Google Sheets connector, turned on.** In Claude, go to **Settings → Connectors**, connect **Google Sheets** (and **Google Drive**, so Claude can find the file by name), and sign in with the Google account that owns the sheet.
   - It asks for access to your Sheets. If you'd rather not give that on your main account, put the sheet on a separate Google account and connect that one.
   - In each chat, make sure the connector is switched on (the connectors or tools menu by the message box).
4. **Add the two skills.** Download the `cost-basis-skill` and `photo-sale-skill` folders, zip each one, and upload them in **Settings → Capabilities → Skills**. In Claude Code, copy the folders into `~/.claude/skills/` instead.
5. **Tell Claude which sheet to use.** The first time, paste your sheet's link into the chat. To skip that step, add the link to your Claude profile preferences or to a project's instructions.

**Optional:** a scanning app that exports a CSV with TCGplayer IDs and market prices (I use [Shiny](https://getshiny.io/), from [Episode 1](../ep01)). Without one, you can type or paste the cards and prices into the chat instead.

**Coming from Episode 1?** Not required. Your Shiny CSV makes adding a lot faster, and the printed name and number on your QR labels help the photo-sale skill match cards. Want QR labels too? Set up [Episode 1](../ep01) first.

## Try it

- "I paid $70 for this lot. Here's the CSV. Add it to my sheet."
- *(photo of a card)* "Sold this for $28."
- "How much did I make today?"

Claude shows you the numbers before it writes anything to the sheet.

## What it doesn't do (yet)

Every label, count and sale goes through Claude, and that uses up a lot of your usage on simple jobs. It's a great way to start, and it proves the idea works. Episode 3 turns it into a website.

Not sponsored by or affiliated with Anthropic, Google, Shiny or TCGplayer.
