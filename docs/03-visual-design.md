# Week 3 — Visual design

**Contract check-in:** Tuesday 2026-12-08
**Deliverable:** "Visual design approved: colours, fonts, home page mockup"

- **Style guide:** `site/style-guide.html` (staging: https://lars-leo.github.io/RSL-Site/style-guide.html)
- **Home page mockup:** the built home page, `site/index.html`, with screenshots in
  `docs/mockups/home-desktop.png` and `docs/mockups/home-phone.png`.

## Colours

**Revised 2026-12-15** (client standup): the navy/teal palette was replaced with the "government
green" of Houston Airports. The source is the live fly2houston.com site: the HOU (Hobby) airport card uses
`#3D5936` text on a `#E5F3E2` tint. No public Houston Airports brand guide with official values was found,
so these are matched from the live site. The RSL DataLink logo keeps its own navy and cyan.

**Revised again 2026-12-15** (Lars): the amber accent read as dated next to the green and was removed.
Primary buttons are now Green 700 with white text on light backgrounds and Mint 400 (the green from the
DataLink logo) with Green 900 text on dark bands. Staging placeholders use a dashed cyan outline.

**Revised again 2026-12-15** (Lars): "crisp off-white / soft white". Mint is replaced by Cream `#F5F3EC` for
buttons and the focus ring on dark bands; the page and header use Paper `#FBFAF7` and alternate sections
Surface `#F3F2EC`. Cards stay pure white so they stand out.

**Modern refresh 2027-01-01** (Lars: "make the site look more modern"): the colours stay the same, used more boldly.
Green 700 now fills the hero and call-to-action panels, which are inset with rounded corners; headings are larger
and sans-serif; buttons are fully round; labels are in sentence case. The last amber (code sample strings) is gone.

| Name | Hex | Use |
|------|-----|-----|
| Green 900 | `#1E3320` | Headings, code panel |
| Green 800 | `#2E4A2B` | Spare dark green |
| Green 700 | `#3D5936` | Houston Airports green: hero and call-to-action panels, buttons, links, labels, keyboard focus ring |
| Green 600 | `#4E7244` | Icons, accents, check markers |
| Green 100 | `#E5F3E2` | Houston Airports tint: icon tiles, callouts |
| Cream | `#F5F3EC` | Primary buttons and focus ring on dark bands |
| Paper | `#FBFAF7` | Page and header background |
| Cyan 600 | `#0891B2` | Staging placeholder outlines only (removed at launch) |
| Ink | `#1C241E` | Body text |
| Slate 600 | `#4A5766` | Secondary text |
| Surface | `#F3F2EC` | Alternate section background |

All text/background pairs used meet WCAG AA contrast: body text on white 15.9:1, Green 700 links on
white 7.8:1 and on the tint 6.8:1, Green 700 buttons with white text 7.8:1, Cream buttons with Green 900 text 12.2:1.
The previous palette (Navy 900 `#0F2A44`, Navy 700 `#1D4466`, Teal 700 `#0E6B77`, Teal 600 `#127C8A`)
is kept in git history.

## Fonts

- Headings: **Schibsted Grotesk**, bold (Google Fonts, free).
- Body and interface: **Inter** (Google Fonts, free).
- Fallbacks: Inter, then the device's system font.

## Approval checklist (client)

- [ ] Colours approved, or real brand colours supplied
- [ ] Fonts approved
- [ ] Home page layout and tone approved
- [ ] Real logo supplied (the current one is a placeholder)
