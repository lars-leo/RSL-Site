# Adding an article

Each article is one file in this folder. When it reaches `main`, the site publishes it as its own
page and adds it to the top of the Articles page within a few minutes. No other file needs editing.

1. On GitHub, open this folder and choose **Add file → Create new file**.
2. Name it with lowercase words joined by hyphens, ending in `.md`. The name becomes the web
   address: `linked-tables.md` becomes `/articles/linked-tables.html`.
3. Paste this in, change the details, and put the article text underneath:

   ```
   ---
   title: Title of the article
   date: 2027-01-05
   summary: One or two sentences shown on the Articles page and in search results.
   original: https://example.com/where-it-was-first-published
   ---

   First paragraph.

   ## A heading

   More text, with **bold**, [a link](https://example.com) or a list:

   - one
   - two
   ```

4. Choose **Commit changes**.

`original` is optional: leave the line out if the article was not published elsewhere first.
Add `draft: yes` to keep an article off the website (this repository is public, so the file itself
can still be read here).

**Pictures:** upload them to `articles/images/`, then write `![What the picture shows](images/name.png)`.

**Embeds:** the "embed" code a site gives you (it starts with `<iframe`) can be pasted into the text.

**To change or remove an article,** edit or delete its file.

**If it does not appear,** open the **Actions** tab. A red run names the file and what to fix; the
live site stays as it was until then.
