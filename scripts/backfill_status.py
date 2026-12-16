#!/usr/bin/env python3
"""Give every _store entry a lifecycle status (see README "Status").

Inserts a status block right after the `kind:` line. It does not re-serialize
the YAML, so the rest of each file is left byte-for-byte as it was. Entries
that already have `status:` are skipped, so it is safe to re-run.

Defaults: a bill is `introduced`; everything else is `in-force`, marked
`status_basis: default` because it was not checked one by one. VERIFIED below
overrides the default with a status that was checked against the source.

    python3 scripts/backfill_status.py          # dry run
    python3 scripts/backfill_status.py --write
"""
import glob, json, os, re, sys

AS_OF = "2026-12-16"

# Checked one by one on AS_OF. Each carries its own basis.
VERIFIED = {
    "uk-cyber-security-and-resilience-bill": {
        "status": "passed",
        "last_action": "2026-12-14 Commons considered the Lords message; Royal Assent pending",
        "source_ids": ["uk-4035"],
        "status_basis": "UK Bills API, bill 4035 stages",
    },
    "ppcda-bill-c-36": {
        "status": "introduced",
        "last_action": "2026-06-15 First reading in the House of Commons",
        "source_ids": ["ca-45-1-c-36"],
        "status_basis": "LEGISinfo, bill 45-1 C-36",
    },
    "safe-social-media-act-bill-c-34": {
        "status": "introduced",
        "last_action": "2026-06-10 First reading in the House of Commons",
        "source_ids": ["ca-45-1-c-34"],
        "status_basis": "the entry's own text; confirm on LEGISinfo",
    },
    "colorado-ai-act": {
        "status": "enacted",
        "effective": "2027-01-01",
        "status_basis": "the entry's own text: delayed to 30 June 2026, then to 1 January 2027",
    },
    "eu-digital-omnibus": {
        "status": "partially-in-force",
        "effective": "2026-07-27 (AI amendments); data amendments still in negotiation",
        "status_basis": "the entry's own text",
    },
}


def block(slug, kind):
    v = VERIFIED.get(slug)
    if v is None:
        v = {"status": "introduced" if kind == "bill" else "in-force", "status_basis": "default"}
    q = json.dumps  # a JSON string is a valid double-quoted YAML scalar
    lines = [f"status: {v['status']}", f"status_as_of: {q(AS_OF)}"]
    for k in ("effective", "last_action"):
        if k in v:
            lines.append(f"{k}: {q(v[k])}")
    if "source_ids" in v:
        lines.append("source_ids:")
        lines += [f"- {s}" for s in v["source_ids"]]
    lines.append(f"status_basis: {q(v['status_basis'])}")
    return "\n".join(lines) + "\n"


def main():
    write = "--write" in sys.argv
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    counts = {}
    for path in sorted(glob.glob(os.path.join(root, "_store", "*.md"))):
        slug = os.path.basename(path)[:-3]
        text = open(path, encoding="utf-8").read()
        head = text.split("---", 2)[1]
        if re.search(r"^status:", head, re.M):
            continue
        m = re.search(r"^kind: *(\S+) *\n", text, re.M)
        if not m:
            print(f"  ! {slug}: no kind: line, skipped")
            continue
        new = text[:m.end()] + block(slug, m.group(1)) + text[m.end():]
        status = re.search(r"^status: (\S+)", block(slug, m.group(1))).group(1)
        counts[status] = counts.get(status, 0) + 1
        if write:
            open(path, "w", encoding="utf-8").write(new)
    print(("wrote " if write else "would write ") + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    missing = set(VERIFIED) - {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(root, "_store", "*.md"))}
    if missing:
        print("  ! VERIFIED names entries that don't exist:", ", ".join(sorted(missing)))


if __name__ == "__main__":
    main()
