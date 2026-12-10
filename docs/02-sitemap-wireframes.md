# Week 2 — Sitemap and wireframes

**Contract check-in:** Tuesday 2026-12-01
**Deliverable:** "Sitemap and wireframes for every page"

The sitemap and wireframes are a single page so they can be reviewed in a browser:
**`site/wireframes.html`** (on staging: https://lars-leo.github.io/RSL-Site/wireframes.html).

## Sitemap

```
Home        /index.html
About       /about.html
Services    /services.html   (#access, #sql-server, #vba, #support, #datalink)
Contact     /contact.html
Privacy     /privacy.html    (footer link)
404         /404.html
```

Header on every page: logo, Home, About, Services, and a "Get in touch" button.
Footer on every page: logo and one-line summary, site links, contact details, copyright, Privacy.

## Wireframes included (desktop and phone for each)

- **Home:** hero, trust bar, 4 service cards, RSL DataLink feature, 4-step process, testimonial, call-to-action band.
- **About:** title band, company story with photo, founder bio with headshot, 3 "why us" points, testimonial, call to action.
- **Services:** title band with jump links, one block per service alternating image side, RSL DataLink block, FAQ, call to action.
- **Contact:** form (name, email, phone, company, topic, message) beside direct contact details; on phones the details come first so the number is one tap away.
- **Privacy and 404:** shared header/footer, single text column / centred message.

## Decisions for the client

1. Is RSL DataLink a section of Services (current plan) or its own page? Client copy received 2026-12-10: `docs/content/rsl-datalink.md`. It is long enough (six tool areas plus benefits) to fill a page of its own if the client wants one.
2. Are testimonials available? If not, the testimonial blocks are replaced with a short list of industries served.
3. Contact form topics: proposed "New database", "Fix or speed up an existing database", "Move to SQL Server", "RSL DataLink", "Something else".
