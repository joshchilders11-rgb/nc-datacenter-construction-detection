"""Measured bytes for memo Section 8, from the manifests in outputs/series/.

Usage: python src/budget_report.py        # prints a Markdown table and a JSON line

The manifests are the record of every streamed read (series runs and the
area step's composite reads). Stored size is measured on disk: the series
folder, the results folder and the composites folder.
"""

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

PROJECT = Path(__file__).resolve().parents[1]
SERIES = PROJECT / "outputs" / "series"
STORED_DIRS = ("outputs/series", "outputs/results", "outputs/composites", "data/raw/parcels")


def summarize(manifests, roles):
    """Group bytes by site role. `roles` maps site_id -> role for the site rows and
    the random parcel rows; area-step manifests are summed separately; status
    manifests (no reads) are listed as skipped."""
    by_role = {}
    methods = Counter()
    area = 0
    skipped = []
    total = 0
    for m in manifests:
        if m.get("kind") == "area_step composites":
            area += int(m.get("bytes_total") or 0)
            total += int(m.get("bytes_total") or 0)
            continue
        if m.get("status"):
            skipped.append(m["site_id"])
            continue
        role = roles.get(m["site_id"], "unknown")
        r = by_role.setdefault(role, {"sites": 0, "s2_bytes": 0, "s1_bytes": 0, "bytes_total": 0})
        r["sites"] += 1
        r["s2_bytes"] += int((m.get("s2") or {}).get("bytes") or 0)
        r["s1_bytes"] += int((m.get("s1") or {}).get("bytes") or 0)
        r["bytes_total"] += int(m.get("bytes_total") or 0)
        total += int(m.get("bytes_total") or 0)
        if m.get("bytes_method"):
            methods[m["bytes_method"]] += 1
    return {"by_role": by_role, "area_step_bytes": area, "bytes_total": total, "skipped": skipped,
            "bytes_method_counts": dict(methods)}


def dir_bytes(path):
    return sum(p.stat().st_size for p in Path(path).rglob("*") if p.is_file())


def main(argv):
    from run_series import load_sites, random_rows
    rows = load_sites()
    roles = {r["site_id"]: r["role"] for r in rows + random_rows(rows)}
    manifests = [json.loads(p.read_text()) for p in sorted(SERIES.glob("*_manifest.json"))]
    out = summarize(manifests, roles)
    out["stored_bytes"] = {d: dir_bytes(PROJECT / d) for d in STORED_DIRS if (PROJECT / d).exists()}
    gb = lambda b: f"{b / 1e9:.2f}"
    print("| Group | Sites | Sentinel-2 GB (sum of per-read machine-wide deltas, upper bound) | Sentinel-1 GB (same) | Total GB (manifest bytes_total: this process where nettop could see it, else machine-wide) |")
    print("|---|---|---|---|---|")
    for role, r in sorted(out["by_role"].items()):
        print(f"| {role} | {r['sites']} | {gb(r['s2_bytes'])} | {gb(r['s1_bytes'])} | {gb(r['bytes_total'])} |")
    print(f"| area step composites | | | | {gb(out['area_step_bytes'])} |")
    print(f"| all streamed reads | | | | {gb(out['bytes_total'])} |")
    print()
    print("Stored on disk: " + "; ".join(f"{d} {gb(b)} GB" for d, b in out["stored_bytes"].items()))
    print(f"Bytes method counts: {out['bytes_method_counts']}; skipped (no reads): {out['skipped']}")
    print(json.dumps({k: v for k, v in out.items() if k != "by_role"}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
