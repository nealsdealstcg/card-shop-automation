# Episode 1: I cried every time I repriced

**Follow along:**
<p>
  <a href="https://www.youtube.com/@NealsDealsTCG"><img src="https://cdn.simpleicons.org/youtube/FF0000" width="20" height="20" alt="YouTube"></a> <a href="https://www.youtube.com/@NealsDealsTCG">@NealsDealsTCG</a> &nbsp;·&nbsp;
  <a href="https://www.instagram.com/nealsdealstcg/"><img src="https://cdn.simpleicons.org/instagram/E4405F" width="20" height="20" alt="Instagram"></a> <a href="https://www.instagram.com/nealsdealstcg/">@nealsdealstcg</a> &nbsp;·&nbsp;
  <a href="https://www.tiktok.com/@nealsdealstcg"><img src="https://cdn.simpleicons.org/tiktok/000000/ffffff" width="20" height="20" alt="TikTok"></a> <a href="https://www.tiktok.com/@nealsdealstcg">@nealsdealstcg</a>
</p>

**[▶ Watch Episode 1 on YouTube](https://youtube.com/shorts/9odFF_mIQLQ)**

QR labels instead of price stickers. Each QR opens the card's live TCGplayer price, so you never reprice a label.

| File | What it is |
|---|---|
| [shiny-to-qr-labels/](shiny-to-qr-labels) | Claude skill: Shiny CSV → label PDF (includes `scripts/make_labels.py`) |
| [how-it-works.md](how-it-works.md) | The idea and the pieces |
| [zebra-label-setup.md](zebra-label-setup.md) | Printer + 1.25" × 1" label setup |

## What I use

- **[Shiny](https://getshiny.io/)**: I scan cards with it and export the collection as a CSV, which gives the skill each card's TCGplayer ID. Any app or spreadsheet that gives you TCGplayer IDs works too.
- **[Zebra ZD420 label printer](https://www.ebay.com/sch/i.html?_nkw=zebra+zd420)** (the Wi-Fi + Bluetooth version), so I can print straight from my phone. It's discontinued, so look for a used one; the new model is the ZD421. Any thermal label printer that prints a PDF works; setup is in [zebra-label-setup.md](zebra-label-setup.md).
- **1.25" × 1" direct thermal labels** with a gap between each label.

Not sponsored by or affiliated with Shiny, TCGplayer or Zebra.
