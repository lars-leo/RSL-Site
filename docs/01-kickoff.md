# Week 1 — Kickoff: scope, page list and client checklist

**Contract check-in:** Tuesday 2026-11-24 (delivered late, 2026-12-10)
**Client:** Richard S. Leonard Inc. ("RSL Inc."), a Nevada S-corporation
**Webmaster:** Lars Leonard
**Final delivery:** Tuesday 2027-01-19 — site live on the company domain, logins and handoff notes turned over

---

## 1. What RSL Inc. does (working assumption)

Taken from the company's existing software (RSL DataLink) until the client confirms:

- Custom **Microsoft Access** database development and repair (forms, reports, VBA).
- **SQL Server / Azure SQL** back ends, including moving Access data to SQL Server.
- **VBA** automation and maintenance of existing databases.
- **RSL DataLink**, the company's own product that lets your AI agent work directly with Access and
  SQL Server databases and their VBA code.

> ✅ Client to confirm: services list, wording, and whether RSL DataLink should be on the site.

## 2. Goals of the site

1. Explain clearly, in plain language, what RSL Inc. does and who it helps.
2. Give the company a credible, professional presence on its own domain.
3. Turn visitors into enquiries (contact form, phone, email).
4. Be easy and cheap to keep running after handoff (no monthly CMS fees, no plugins to patch).

## 3. Scope

**In scope (this contract)**

- A small static website: 4 main pages plus a privacy page and a "page not found" page.
- Works on phones, tablets and desktops.
- Contact form that emails the company.
- SEO basics: page titles, descriptions, social preview, sitemap.xml, robots.txt.
- Staging site for review during the build.
- Go-live on the company domain with HTTPS.
- Handoff: logins, how-to-edit notes, and where everything is hosted.

**Out of scope (can be quoted separately)**

- Online store, payments, customer login or client portal.
- Blog with a content management system.
- Writing large amounts of new copy, professional photography, or logo design.
- Ongoing maintenance after 2027-01-19.

## 4. Page list (agreed scope)

| # | Page | Purpose | Built in |
|---|------|---------|----------|
| 1 | **Home** | Who we are, what we do, why us, call to action | Week 4 (Dec 15) |
| 2 | **About** | Company story, Richard S. Leonard bio, experience | Week 5 (Dec 22) |
| 3 | **Services** | Access, SQL Server, VBA, RSL DataLink, how we work | Week 5 (Dec 22) |
| 4 | **Contact** | Form, phone, email, service area, hours | Week 6 (Dec 29) |
| — | Privacy | Short privacy notice for the contact form | Week 6 |
| — | 404 | Friendly "page not found" | Week 4 |

> Option for the client: a separate **RSL DataLink** product page. Not in the base scope; it is
> currently a section of the Services page.

## 5. Technical approach

- **Plain HTML + CSS** with a few lines of JavaScript (mobile menu). No framework, no database,
  nothing to update or patch. Fast and secure by default.
- **Source:** GitHub repository `lars-leo/RSL-Site`. Every change is reviewed in a pull request.
- **Staging:** GitHub Pages, deployed automatically from the `main` branch.
- **Production (proposed):** the same GitHub Pages site pointed at the company domain, with free
  HTTPS. If the client prefers an existing host, the built `_site/` folder (see README) can be uploaded there.
- **Contact form (week 6):** a form-to-email service such as Formspree (free tier) or the
  existing host's form handler. To be decided with the client.

## 6. Still needed from the client

Placeholders are used everywhere until these arrive. Each item blocks the week shown.

### Brand assets
- [ ] **Logo** — vector (SVG, EPS or PDF) preferred; high-resolution PNG at minimum. *(needed for week 4 final polish)*
- [ ] Brand colours or fonts already in use, if any (business cards, letterhead). *(week 3 approval)*
- [ ] Approval of the proposed colours and fonts in `docs/03-visual-design.md`. *(week 3)*

### Photos
- [ ] Headshot of Richard S. Leonard. *(week 5, About)*
- [ ] Any office, team or project photos (screenshots of real databases are fine if no client data shows). *(week 5)*
- [ ] Permission to use stock photography where we have no real photo. *(week 5)*

### Copy (text)
- [ ] Confirm the services list in section 1 and any services to add or remove. *(week 5)*
- [x] RSL DataLink product copy — received 2026-12-10, see `docs/content/rsl-datalink.md`. *(week 5)*
- [ ] Company story / history for About: founding year, experience, notable work. *(week 5)*
- [ ] Short bio for Richard S. Leonard. *(week 5)*
- [ ] 2–3 client testimonials, with permission to publish names (or first name + industry). *(week 5)*
- [ ] Industries or kinds of clients served. *(week 5)*
- [ ] Contact details to publish: phone, email, mailing address or service area, hours. *(week 6)*
- [ ] Where contact-form messages should be sent. *(week 6)*

### Access
- [ ] **Domain name** the site will live on (for example `rslinc.com`). *(week 6 at the latest)*
- [ ] **Domain registrar login** (or someone who can add DNS records). Needed to point the
      domain at the site. *(week 7)*
- [ ] Current hosting, if any: provider and login, or confirmation that there is none. *(week 6)*
- [ ] Is there an existing website or email on that domain that must keep working? (DNS changes
      must not break company email.) *(week 6)*
- [ ] Google Business Profile / analytics accounts, if any. *(week 8, optional)*

## 7. Weekly check-ins

Tuesdays, per the contract schedule. Each week's deliverable is in this repository and on the
staging site, so it can be reviewed before or during the call.
