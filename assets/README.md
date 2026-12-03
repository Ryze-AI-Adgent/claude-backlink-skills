# Images in this folder

These files use existing logos, text, and sample results.

| File | What it is | Source |
|---|---|---|
| `ryze-logo-light.png`, `ryze-logo-dark.png` | Ryze mark, black for light theme, white for dark theme | Unchanged copies of `logo/light.png` and `logo/dark.png` from Ryze's public help-centre source, github.com/Ryze-AI-Adgent/mintlify-docs, commit eb9644b (2026-11-27), served at `help.get-ryze.ai` |
| `ryze-wordmark-light.png`, `ryze-wordmark-dark.png` | The Ryze mark plus the words "Ryze AI" | Made by a script from the two files above and the DejaVu Sans Bold font, no other drawing |
| `icon.png` (also `connector/.claude-plugin/icon.png`) | Plugin icon, 512 x 512 | The Ryze mark from `ryze-logo-dark.png`, scaled and centred on black by a script, no other drawing |
| `social-preview.png` | Social preview, 1280 x 640: "Claude backlink skills" and "Backlink gap, toxic links and disavow check, link prospects and lost links, from your link tool exports or live through Ryze AI" | Plain HTML text with `ryze-wordmark-light.png`, rendered by headless Chrome |
| `logos/*.svg`, `tiles/*.svg` | Platform and agent logos; tiles are the same logos in white on the brand colour | simple-icons (CC0-1.0), see `logos/SOURCE.txt` and `logos/SIMPLE-ICONS-LICENSE-CC0.md`. Brand marks remain trademarks of their owners |
| `features/skill-and-ryze.gif`, `features/skill-and-ryze.html`, `features/anim/*` | The animation "skills on their own / skills + Ryze" | HTML and CSS rendered into a GIF. The counts come from the [sample toxic backlink audit](../examples/real-run-toxic.md). |

Permission to reuse the Ryze logo is not stated on the Ryze pages.
