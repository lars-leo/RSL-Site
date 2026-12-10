# Client copy — RSL DataLink

**Received from client:** 2026-12-10 (Richard S. Leonard)
**Status:** Client-supplied, approved wording. Use as written; do not edit without client sign-off.
**Used on:**
- `site/services.html#datalink` — the RSL DataLink block (Week 5, Dec 22). Primary home for this copy.
- `site/index.html` — the home-page "Our product" feature. The current short text there can be
  tightened to match the tagline and first paragraph below.
- Bears on open decision #1 in `docs/02-sitemap-wireframes.md` (Services section vs. its own page).

---

## RSL DataLink

**The missing bridge between AI assistants and your Microsoft Access + SQL Server stack.**

RSL DataLink is a Model Context Protocol (MCP) server that gives Claude — in Claude Desktop,
Claude Code, or VS Code — safe, first-class access to the databases real businesses still run on.
No more copy-pasting schemas, hand-writing queries, or babysitting the VBA editor. You describe the
outcome; Claude does the work directly against your live `.accdb`, `.mdb`, and SQL Server databases.

Built to run in-process with 32-bit Office, it talks to Access the way Access expects to be talked
to — through COM and DAO, with the hard-won edge cases already handled: cold-launch fallbacks,
linked-table relinking, modal-dialog watchdogs, and system-table permission hints.

### What it does — 60 tools across six areas

- **Data & SQL** — query and modify Access and SQL Server, sample tables, row counts, run saved queries.
- **Schema & metadata** — read Access and SQL schemas, views, indexes, triggers, stored procedures,
  functions, and permissions; compare schemas across databases.
- **VBA, live** — read, search, import/export, compile, and run VBA in a running Access instance;
  surgical line- and procedure-level editing through the VBE.
- **Forms & reports** — open, close, inspect layout and properties, and capture form images.
- **Connections & references** — manage named connections, ping them, relink tables, and audit
  broken or registered references.
- **Governance** — licensing and read-only enforcement so write operations only happen when authorized.

### Why it matters

- **Meets you where your data already lives** — no migration, no rewrite.
- **Production-aware** — a read-only mode and a licensing gate keep writes deliberate.
- **Battle-tested** — every tool error carries a plain-language hint that tells Claude (and you)
  exactly what to do next.

---

**RSL DataLink — turn "I wish I could just ask the database" into a one-line request.**
