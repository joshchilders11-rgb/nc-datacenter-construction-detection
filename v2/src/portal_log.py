"""Read the committed log of Loudoun permit-portal lookups.

One line per clearing-type record found for a parcel, or one line with empty
record fields when a lookup found none:

    pin|module|found|parsed|record|kind|applied|done|status|main_parcel

module: plans or permits. found: the portal's "Found N results" for the parcel.
parsed: how many of them were read. kind: GB grading bond, EG early-grading plan,
LD land disturbance permit, NB new building permit. applied / done: the portal's
Applied Date and its Completion Date (plans) or Issued Date (permits).
Descriptions are not kept; they can carry people's names.
"""

KINDS = {
    "GB": ("Grading - Grading Bond", ""),
    "EG": ("Engineering Plan", "early grading"),
    "LD": ("Land Disturbance", ""),
    "NB": ("Building Commercial - New Construction", ""),
}
MODULES = ("plans", "permits")


def checksum(lines):
    """Position-weighted character sum; the same sum is computed in the browser
    when the lines are produced, so a copying error is caught."""
    text = "\n".join(lines)
    total = 0
    for i, ch in enumerate(text):
        total = (total + ord(ch) * (i % 997 + 1)) % 1_000_000_007
    return total


def parse(lines):
    out = {}
    for line in lines:
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        parts = line.split("|")
        if len(parts) != 10:
            raise ValueError(f"expected 10 fields, got {len(parts)}: {line!r}")
        pin, module, found, parsed, rec, kind, applied, done, status, main = parts
        if module not in MODULES:
            raise ValueError(f"unknown module in {line!r}")
        found, parsed = int(found), int(parsed)
        if parsed != found:
            raise ValueError(f"{pin} {module}: read {parsed} of {found} results")
        e = out.setdefault(pin, {"plans": None, "permits": None, "plans_found": None, "permits_found": None})
        if e[module] is None:
            e[module] = []
        e[f"{module}_found"] = found
        if not rec:
            continue
        if kind not in KINDS:
            raise ValueError(f"unknown kind {kind!r} in {line!r}")
        typ, desc = KINDS[kind]
        e[module].append({"n": rec, "a": applied, "c": done, "s": status, "p": main, "t": typ, "d": desc})
    return out
