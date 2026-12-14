"""Which county-inventory parcels become test positives (v2/MEMO.md Section 3).

Pure logic on records read from the Loudoun County permit portal (LandMARC).
A record is a dict with the portal's fields: n (plan or permit number),
a (Applied Date), t (Type), c (Completion Date for plans, Issued Date for
permits), s (Status), p (Main Parcel), d (Description). Dates are MM/DD/YYYY
as the portal prints them.
"""

import datetime as dt

EARLIEST = dt.date(2014, 1, 1)            # memo Section 3, rule 3
SENTINEL_ERA_FROM = dt.date(2017, 7, 1)   # memo Section 3, rule 3
AS_OF = dt.date(2026, 12, 14)             # the day the test set was built
LATEST = dt.date(2025, 12, 14)            # 12 months before AS_OF (memo Section 9, deviation 1)
MIN_DISTANCE_M = 600.0                    # memo Section 2
TOUCH_M = 1.0                             # parcels this close count as touching
DEAD_STATUSES = ("withdrawn", "void", "denied", "cancel", "reject", "expired", "inactive")


def us_date(text):
    text = (text or "").strip()
    if not text:
        return None
    m, d, y = text.split("/")
    return dt.date(int(y), int(m), int(d))


def _dead(rec):
    s = (rec.get("s") or "").lower()
    return any(w in s for w in DEAD_STATUSES)


def clearing_events(plans, permits):
    """Dated clearing-type records, earliest first: grading bond (application date),
    early-grading plan (approval date), land disturbance permit (issue date)."""
    out = []
    for r in plans or []:
        if _dead(r):
            continue
        typ, desc = (r.get("t") or "").lower(), (r.get("d") or "").lower()
        if r["n"].upper().startswith("GBOND") or "grading bond" in typ:
            d, kind = us_date(r.get("a")), "grading bond applied"
        elif "early grading" in desc or "early clearing" in desc:
            d, kind = us_date(r.get("c")), "early grading plan approved"
        else:
            continue
        if d:
            out.append({"date": d, "kind": kind, "record": r["n"], "main_parcel": r.get("p", "")})
    for r in permits or []:
        if _dead(r):
            continue
        if "land disturb" in (r.get("t") or "").lower():
            d = us_date(r.get("c"))
            if d:
                out.append({"date": d, "kind": "land disturbance permit issued", "record": r["n"], "main_parcel": r.get("p", "")})
    return sorted(out, key=lambda e: (e["date"], e["record"]))


def building_events(permits):
    """New commercial building permits by issue date, earliest first. A house, or an
    electrical or zoning permit for new construction, is not one."""
    out = []
    for r in permits or []:
        if _dead(r):
            continue
        typ = (r.get("t") or "").lower()
        if typ.startswith("building") and "commercial" in typ and "new" in typ:
            d = us_date(r.get("c"))
            if d:
                out.append({"date": d, "kind": "new building permit issued", "record": r["n"], "main_parcel": r.get("p", "")})
    return sorted(out, key=lambda e: (e["date"], e["record"]))


def decide(pin, plans, permits, dev_pins):
    """Include or exclude one parcel. `permits` is None until the permit module
    has been read for the parcel; a parcel is never included without it."""
    base = {"pin": pin, "event_date": "", "event_kind": "", "event_record": "", "group": "", "first_building": ""}
    if pin in dev_pins:
        return {**base, "decision": "exclude", "reason": "development-set parcel"}
    clearing = clearing_events(plans, permits)
    if not clearing and permits is None and plans is not None:
        # the permit module could still hold a land disturbance permit
        return {**base, "decision": "needs permit lookup", "reason": "no grading record among the plans"}
    if not clearing:
        return {**base, "decision": "exclude", "reason": "no dated clearing record"}
    ev = clearing[0]
    out = {**base, "event_date": ev["date"].isoformat(), "event_kind": ev["kind"], "event_record": ev["record"]}
    if ev["main_parcel"] != pin:
        # The portal lists the record under this parcel, but it is filed for another
        # (or no) main parcel: it cannot date this parcel's clearing or be ruled out.
        return {**out, "decision": "exclude",
                "reason": f"earliest clearing record {ev['record']} ({ev['date']}) is filed under another main parcel"}
    if ev["date"] < EARLIEST:
        return {**out, "decision": "exclude", "reason": f"first clearing record {ev['record']} ({ev['date']}) is before 2014"}
    if permits is None:
        return {**out, "decision": "needs permit lookup", "reason": "permit module not read yet"}
    buildings = building_events(permits)
    if buildings:
        b = buildings[0]
        out["first_building"] = b["date"].isoformat()
        if b["date"] < ev["date"]:
            if b["date"] < EARLIEST:
                return {**out, "decision": "exclude", "reason": f"new building permit {b['record']} ({b['date']}) is before 2014"}
            return {**out, "decision": "exclude",
                    "reason": f"earlier new building permit {b['record']} ({b['date']}) with no clearing record before it"}
    if ev["date"] > LATEST:
        return {**out, "decision": "exclude", "reason": f"event {ev['date']} leaves less than 12 months of record after it"}
    out["group"] = "sentinel_era" if ev["date"] >= SENTINEL_ERA_FROM else "early"
    return {**out, "decision": "include", "reason": ""}


def group_sites(parcels):
    """Parcels that share one event record and touch each other are one site.
    `parcels`: dicts with pin, event_record and geom (metric CRS). Returns lists of pins."""
    groups = []
    for p in parcels:
        hits = [g for g in groups if any(q["event_record"] == p["event_record"] and q["geom"].distance(p["geom"]) <= TOUCH_M for q in g)]
        merged = [p] + [q for g in hits for q in g]
        groups = [g for g in groups if g not in hits] + [merged]
    return [[q["pin"] for q in g] for g in groups]


def too_close(geom, others, min_m=MIN_DISTANCE_M):
    return any(geom.distance(o) <= min_m for o in others)
