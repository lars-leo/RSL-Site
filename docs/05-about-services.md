# Week 5 — About + Services (draft)

**Contract check-in:** Tuesday 2026-12-22
**Deliverable:** "About + Services pages"
**Source of the 2026-12-15 changes:** weekly client standup notes (Lars).

## What changed

- **Colour theme** moved from navy/teal to Houston Airports green. See `03-visual-design.md` for values,
  where they came from and contrast checks.
- **About** (`site/about.html`): positioning as the bridge between modern AI and legacy systems; the
  "developer long gone, no documentation" review offer; why RSL DataLink exists; how RSL works.
- **Services** (`site/services.html`): legacy system assessment (lead service), the four build/support
  services, RSL DataLink (client-approved copy from `content/rsl-datalink.md`, unchanged), a
  "For consultants" section, and a "Microsoft Access specifics" details section with expandable topics.

Technical claims on the Services page are taken from the RSL DataLink README (v0.8.4 era): file-level
vs live COM access, VBE save reporting, design-lock (3734) fallback, locked `MSysObjects`, read-only mode
and licensing, requirements.

## Questions for the client (needed before sign-off)

### About
1. What year did Richard start working with Access / VBA / SQL Server, and in which industries?
2. One or two sentences of background: education, past employers or roles, notable systems.
3. A headshot (or approve going without a photo).
4. City for "Based in [City], Nevada", and whether remote work for clients anywhere is correct.
5. Any Microsoft certifications or memberships to list? If none, the card is removed.
6. Roughly how many legacy systems has Richard reviewed or rescued? A number or two short examples.
7. OK to say "one-person company by design" publicly?

### Legacy system assessment
8. Turnaround time for an assessment.
9. Pricing: fixed fee, starting price, or "quote on request"?
10. Deliverable format: written PDF report, walkthrough call, both?
11. Does Richard need remote access, or will he accept a copy of the database? (Affects the wording on data handling.)

### RSL DataLink for consultants
12. Pricing model: per seat, per year, per client site? Is there a trial, and how long?
13. Partner or volume terms for consulting firms?
14. How are license keys delivered and renewed (email, portal)?
15. Is the product sold now, or should the page say "available to selected consultants" / "join the waitlist"?
16. Is the tool count still 60? (Client copy says 60; confirm before launch since releases add tools.)
17. The home page says "Runs on your own machine; your data stays with you." The server runs locally and
    licenses are checked offline, but data Claude reads is sent to the AI service the consultant uses.
    Suggest rewording to "Runs on your own machine; RSL Inc. never receives your data." Approve?

### Theme
18. Confirm the green matches what the client means by Houston Airports "government green"
    (`#3D5936`, from the HOU card on fly2houston.com). If they have an official brand sheet, we will match it.
19. The RSL DataLink logo keeps its own navy and cyan. OK, or should a green variant of the logo be made?
