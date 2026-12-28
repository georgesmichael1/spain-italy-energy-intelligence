#!/usr/bin/env python3
"""Integrity checks for the store. Run from the repo root: python3 tools/audit.py

Checks, in order:
  1. duplicate ids in facts, news and borders
  2. every fact and news row has a source_name, source_url and checked date
  3. numeric values sit inside a plausible range for their unit
  4. series are well formed: every point has the same keys, and any period series has unique periods
  5. borders carry an id and a source
  6. the store's own updated stamp is not older than the newest checked date it carries
  7. every fact and series id the dashboard refers to exists in the store, so no page can render a blank

Exit code is 1 if anything fails, so it can gate a commit.
"""
import json
import sys
from collections import Counter

FAIL = []


def load(name):
    with open(name, encoding="utf-8") as fh:
        return json.load(fh)


def check(cond, message):
    if not cond:
        FAIL.append(message)


def main():
    facts_doc = load("facts.json")
    news_doc = load("news.json")
    borders_doc = load("interconnectors.json")
    facts = facts_doc["facts"]
    series = facts_doc.get("series", [])
    news = news_doc["news"]
    borders = borders_doc["interconnectors"]

    for name, rows in (("facts", facts), ("news", news), ("borders", borders)):
        dups = [k for k, v in Counter(r.get("id") for r in rows).items() if v > 1]
        check(not dups, "%s: duplicate ids %s" % (name, dups))

    for row in facts + news:
        for field in ("source_name", "source_url", "checked"):
            check(row.get(field), "%s: missing %s" % (row.get("id"), field))
    for row in borders:
        for field in ("id", "route", "source_url", "checked"):
            check(row.get(field), "border %s: missing %s" % (row.get("route"), field))

    # Ranges are deliberately wide: this catches a unit mix-up or a stray digit,
    # not economic plausibility. MW covers national queue aggregates, and EUR/MWh
    # covers capital costs per MWh of storage as well as market prices. The floor
    # is -1000 because the Single Day-Ahead Coupling's harmonised minimum clearing
    # price is -600 EUR/MWh, a published price a row may legitimately carry.
    ranges = {"MW": (0, 600000), "GWh": (-50000, 400000), "MWh": (-1e9, 5e8),
              "EUR/MWh": (-1000, 500000), "%": (-100, 100)}
    for row in facts:
        value, unit = row.get("value"), row.get("unit")
        if isinstance(value, (int, float)) and unit in ranges:
            low, high = ranges[unit]
            check(low <= value <= high,
                  "%s: %s %s outside %s..%s" % (row["id"], value, unit, low, high))

    for s in series:
        points = s.get("points") or []
        check(bool(points), "series %s: no points" % s.get("id"))
        if not points:
            continue
        keys = {tuple(sorted(p)) for p in points}
        check(len(keys) == 1, "series %s: points have differing keys" % s.get("id"))
        if "period" in points[0]:
            dups = [k for k, v in Counter(p["period"] for p in points).items() if v > 1]
            check(not dups, "series %s: duplicate periods %s" % (s.get("id"), dups))

    # 6. The dashboard's freshness line reads meta.updated, so a stamp older than the
    # newest check in the store makes the page claim to be staler than it is. Caught on
    # 27 December 2026, when the stamp read 26 December through a day of edits.
    checked_dates = []
    for row in facts + news:
        d = row.get("checked")
        if isinstance(d, str) and len(d) >= 10:
            checked_dates.append(d[:10])
    for s in series:
        d = s.get("checked")
        if isinstance(d, str) and len(d) >= 10:
            checked_dates.append(d[:10])
    meta_updated = str((facts_doc.get("meta") or {}).get("updated") or "")[:10]
    if checked_dates:
        newest = max(checked_dates)
        check(meta_updated >= newest,
              "meta.updated (%s) is older than the newest checked date in the store (%s), so the dashboard's freshness line is wrong"
              % (meta_updated, newest))

    # 7. the dashboard must not refer to an id the store does not hold: a missing one renders as a blank on the page
    import os
    import re
    dash = "index.html"
    if os.path.exists(dash):
        page = open(dash, encoding="utf-8").read()
        fact_ids = {r.get("id") for r in facts}
        series_ids = {s.get("id") for s in series}
        for ref in sorted(set(re.findall(r"fact\('([^']+)'\)", page))):
            check(ref in fact_ids,
                  "dashboard refers to fact '%s', which is not in facts.json, so that page renders a blank" % ref)
        for ref in sorted(set(re.findall(r"id==='([^']+)'", page))):
            check(ref in series_ids,
                  "dashboard refers to series '%s', which is not in facts.json, so that page renders a blank" % ref)

    print("facts %d, series %d, news %d, borders %d"
          % (len(facts), len(series), len(news), len(borders)))
    if FAIL:
        print("\n%d problem(s):" % len(FAIL))
        for f in FAIL:
            print(" -", f)
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
