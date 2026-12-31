# API Evangelist Regulations

The regulations, rules, and legal frameworks that govern API operations across
regulated industries — the laws behind the machine-readable standards catalogued
at [standards.apievangelist.com](https://standards.apievangelist.com).

Published at **[regulations.apievangelist.com](https://regulations.apievangelist.com)**.

Where a **Standard** is the technical, machine-readable contract (OpenAPI, FAPI,
the UK Open Banking Read/Write spec), a **Regulation** is the law or mandated
framework that requires it (PSD2, the CMA Open Banking Order, Dodd-Frank §1033,
Australia's Consumer Data Right, Canada's Consumer-Driven Banking framework).

This is a Jekyll site: one file per regulation in `_store/<slug>.md`, rendered by
`_layouts/store.html`, listed on `index.html`. Each entry links to:

- the **standards that implement it** (`standards:` frontmatter → standards.apievangelist.com),
- the **API Evangelist papers that reference it** (`papers:` frontmatter → papers.apievangelist.com), and
- the **blog posts** that discuss it (`posts:` frontmatter).

Deploys via GitHub Pages on push to `main` — no build step. Mirrors the structure
of the [api-evangelist/standards](https://github.com/api-evangelist/standards) repo.

## Status

Every entry carries a lifecycle status, so a page (and anything that reads the
catalog) can tell law in force from law on its way.

| `status` | Meaning |
|---|---|
| `introduced` | A bill has been introduced and binds no one |
| `committee` | A committee is working on it (hearing, mark-up, report) |
| `passed-chamber` | Passed one chamber of the legislature |
| `passed` | Passed the whole legislature; waiting for assent or signature |
| `enacted` | Law, but not yet in force (give `effective`) |
| `partially-in-force` | Some parts apply now, others later or still being negotiated |
| `in-force` | Applies now |
| `repealed` / `dead` | No longer law / never will be |

Fields that go with it:

- `status_as_of` — the date the status was last checked.
- `status_basis` — where the status came from. `default` means it was set by
  `scripts/backfill_status.py` (in force, or introduced for a bill) and has not
  been checked one by one.
- `effective` — when it first applied (or applies, for `enacted`). For guidance and industry
  policies, which have no statutory commencement, the date of the current version.
- `phases` — staged application: a list of `date` + `what`. For EU acts the dates are the
  official dates of effect from EUR-Lex (Cellar); a date moved by an amending act names that act.
- `last_action` — the latest official action on a bill, with its date.
- `source_ids` — ids from the legislation watch (`us-119-hr-11301`,
  `ca-45-1-c-36`, `uk-4035`, `eu-<CELLAR id>`), so a stage change on a tracked
  bill can be matched back to its entry.
- `preview_checks` — for a bill: what a provider could show from the outside if
  it became law (`check`, `evidence`, `hook` = the section). Never weighted in a
  score until enacted.

Bills enter the catalog when the legislation watch marks them **track**, not
when they first appear. Anything that scores against this catalog must read
`in-force` and `partially-in-force` only.
