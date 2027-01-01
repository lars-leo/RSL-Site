# RSL Inc. website

Website for Richard S. Leonard Inc. (RSL Inc.), built under the webmaster contract
(schedule: `Webmaster Contract – Schedule & Payment Chart.xlsx`, final delivery 2027-01-19).

## Layout

| Path | What it is |
|------|------------|
| `site/` | The website itself: plain HTML, CSS and a little JavaScript. |
| `articles/` | One Markdown file per article. See `articles/README.md` to add one. |
| `tools/build_site.py` | Copies `site/` to `_site/` and adds the article pages. Runs on every deploy. |
| `site/wireframes.html` | Week 2: sitemap and wireframes for every page |
| `site/style-guide.html` | Week 3: colours, fonts and components |
| `site/index.html` | Week 4: home page (also the full visual mockup) |
| `docs/01-kickoff.md` | Week 1: scope, page list and what is still needed from the client |
| `docs/02-sitemap-wireframes.md` | Week 2 notes |
| `docs/03-visual-design.md` | Week 3 notes and approval checklist |
| `docs/06-contact-form.md` | Week 6: contact form and how to connect it to email |
| `docs/mockups/` | Home page screenshots, desktop and phone |
| `docs/content/` | Client-supplied copy, ready to drop into pages (e.g. `rsl-datalink.md`) |
| `.github/workflows/pages.yml` | Builds the site and deploys it to GitHub Pages on every push to `main` |

## Preview locally

Open `site/index.html` in a browser, or run `python -m http.server -d site 8000` and visit
http://localhost:8000.

To see the articles too, build first and serve the result:

```
pip install -r tools/requirements.txt
python tools/build_site.py
python -m http.server -d _site 8000
```

If the site ever moves to another host, upload `_site/`, not `site/`.

## Staging

GitHub Pages, deployed automatically from `main`:
https://lars-leo.github.io/RSL-Site/

One-time setup: repository **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Placeholders

Anything still waiting on the client is wrapped in a dashed amber outline (`.placeholder`) and
listed in `docs/01-kickoff.md` section 6. Search for `placeholder` and `[` to find them all.
Remove the staging banner and `noindex` tags at go-live.

## Changing the CSS or JS

Browsers cache `styles.css` and `main.js` for a while, so visitors can see old colours after a deploy.
Every page links them with a version tag (`styles.css?v=2026-12-15c`). When you change either file,
change the tag in every `site/*.html` page to a new value (for example today's date) so browsers fetch the new file.
