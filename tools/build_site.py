# ============================================================
# RSL Inc. website - build_site.py
# ------------------------------------------------------------
# 2026-12-31  Original creation: copy site/ to _site/ and turn articles/*.md into pages
# ============================================================
"""Build the publishable site in _site/.

Copies site/ as it is, then for every Markdown file in articles/ writes
_site/articles/<file name>.html and adds it to the list on articles.html, newest first.
The header, footer and <head> of each article page come from site/articles.html,
so a change made there reaches every article.

Usage:  pip install -r tools/requirements.txt
        python tools/build_site.py
"""
import datetime
import html
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE, SOURCE, OUT = ROOT / "site", ROOT / "articles", ROOT / "_site"
FIELDS = {"title", "date", "summary", "original", "draft"}
LIST_RE = re.compile(r"<!-- ARTICLES:START.*?ARTICLES:END -->", re.S)


class ArticleError(Exception):
    pass


def read_article(path):
    """Return the article's fields plus its body as HTML."""
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.md", path.name):
        raise ArticleError("file name must be lowercase words joined by hyphens, like my-article.md")
    match = re.match(r"---\s*\n(.*?)\n---\s*(?:\n|$)(.*)", path.read_text(encoding="utf-8-sig"), re.S)
    if not match:
        raise ArticleError("must start with a details block between two --- lines")
    art = {}
    for line in filter(str.strip, match[1].splitlines()):
        key, colon, value = line.partition(":")
        key = key.strip().lower()
        if not colon or key not in FIELDS:
            raise ArticleError(f"unknown line in the details block: {line!r}")
        value = value.strip()
        if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        art[key] = value
    for key in ("title", "date", "summary"):
        if not art.get(key):
            raise ArticleError(f"'{key}:' is missing")
    try:
        art["date"] = datetime.date.fromisoformat(art["date"])
    except ValueError:
        raise ArticleError("date must look like 2027-01-05") from None
    if art.get("original") and not re.match(r"https?://", art["original"]):
        raise ArticleError("original must be a full web address starting with https://")
    if not match[2].strip():
        raise ArticleError("there is no article text under the details block")
    art["slug"] = path.stem
    art["body"] = markdown.markdown(match[2], extensions=["extra", "sane_lists"], output_format="html")
    return art


def time_tag(day):
    return f'<time datetime="{day.isoformat()}">{day:%B} {day.day}, {day.year}</time>'


def list_html(articles):
    items = "\n".join(
        f"""          <li>
            {time_tag(a['date'])}
            <h2><a href="articles/{a['slug']}.html">{html.escape(a['title'])}</a></h2>
            <p>{html.escape(a['summary'])}</p>
          </li>""" for a in articles)
    return f'<ul class="article-list">\n{items}\n        </ul>'


def sub_once(pattern, replacement, page):
    page, count = re.subn(pattern, lambda _: replacement, page, count=1, flags=re.S)
    if not count:
        raise ArticleError(f"site/articles.html no longer contains {pattern!r}, which the build needs")
    return page


def article_page(template, art):
    # Article pages sit one folder down, so point the shared links back up.
    page = re.sub(r'((?:href|src)=")(?![a-z][a-z0-9+.-]*:|[#/])', r"\1../", template, flags=re.I)
    title, summary = html.escape(art["title"]), html.escape(art["summary"])
    original = ""
    if art.get("original"):
        original = (f'\n        <p class="article__original">First published at '
                    f'<a href="{html.escape(art["original"])}">{html.escape(re.sub(r"^https?://(www[.])?", "", art["original"]).split("/")[0])}</a>.</p>')
    main = f"""<main id="main">
    <article class="section">
      <div class="container article">
        <p class="article__back"><a href="../articles.html">All articles</a></p>
        <h1>{title}</h1>
        <p class="article__meta">{time_tag(art['date'])}</p>
        <div class="article__body">
{art['body']}
        </div>{original}
      </div>
    </article>
  </main>"""
    page = sub_once(r'<main id="main">.*?</main>', main, page)
    page = sub_once(r"<title>.*?</title>", f"<title>{title} | RSL Inc.</title>", page)
    page = sub_once(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{summary}">', page)
    page = sub_once(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', page)
    page = sub_once(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{summary}">', page)
    return sub_once(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">', page)


def main():
    articles, errors = [], []
    for path in sorted(SOURCE.glob("*.md")):
        if path.name == "README.md":
            continue
        try:
            art = read_article(path)
        except (ArticleError, UnicodeDecodeError) as err:
            errors.append(f"articles/{path.name}: {err}")
            continue
        if art.get("draft", "").lower() not in ("yes", "true"):
            articles.append(art)
    if errors:
        sys.exit("Nothing was published. Fix these and try again:\n  " + "\n  ".join(errors))
    articles.sort(key=lambda a: (a["date"], a["slug"]), reverse=True)

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SITE, OUT)
    template = (SITE / "articles.html").read_text(encoding="utf-8")
    try:
        if articles:
            (OUT / "articles.html").write_text(sub_once(LIST_RE.pattern, list_html(articles), template), encoding="utf-8")
        (OUT / "articles").mkdir(exist_ok=True)
        shutil.copytree(SOURCE / "images", OUT / "articles" / "images", ignore=shutil.ignore_patterns(".gitkeep"))
        for art in articles:
            (OUT / "articles" / f"{art['slug']}.html").write_text(article_page(template, art), encoding="utf-8")
    except ArticleError as err:
        sys.exit(str(err))
    print(f"Built _site/ with {len(articles)} article(s).")


if __name__ == "__main__":
    main()
