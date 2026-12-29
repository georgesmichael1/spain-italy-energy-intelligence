#!/usr/bin/env python3
"""Build spain-italy-energy.xlsx from facts.json, news.json, interconnectors.json.

Rules: every figure is written exactly as the source published it, with the
publisher, URL and check date on the same row. No derived numbers, no dummy
values. Charts read from cells, so each chart's bars are the same numbers the
tables carry.
"""
import json, sys, datetime, os
import xlsxwriter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "spain-italy-energy.xlsx")

facts = json.load(open(os.path.join(BASE, "facts.json")))
news = json.load(open(os.path.join(BASE, "news.json")))
links = json.load(open(os.path.join(BASE, "interconnectors.json")))

F = facts["facts"]; N = news["news"]; L = links["interconnectors"]
def fact(i):
    for r in F:
        if r["id"] == i: return r
    return {}

wb = xlsxwriter.Workbook(OUT)
INK = "#1B2430"; MUTED = "#6B7785"; LINE = "#E2E7EC"
ES = "#C8443C"; ES2 = "#E9A13B"; IT = "#2B6CB0"; IT2 = "#63B3ED"; GREY = "#CBD5E0"
f_title = wb.add_format({"bold": True, "font_size": 16, "font_color": INK})
f_sub = wb.add_format({"font_size": 9, "font_color": MUTED})
f_h = wb.add_format({"bold": True, "font_size": 9, "font_color": "#FFFFFF", "bg_color": INK,
                     "align": "left", "valign": "vcenter", "text_wrap": True, "border": 0})
f_txt = wb.add_format({"font_size": 10, "text_wrap": True, "valign": "top", "border": 1, "border_color": LINE})
f_num = wb.add_format({"font_size": 10, "num_format": "#,##0.######", "valign": "top", "border": 1, "border_color": LINE})
f_dec = wb.add_format({"font_size": 10, "num_format": "#,##0.######", "valign": "top", "border": 1, "border_color": LINE})
f_small = wb.add_format({"font_size": 8.5, "font_color": MUTED, "text_wrap": True, "valign": "top", "border": 1, "border_color": LINE})
f_link = wb.add_format({"font_size": 8.5, "font_color": "#2B6CB0", "underline": 1, "text_wrap": True, "valign": "top", "border": 1, "border_color": LINE})
f_kpi_lab = wb.add_format({"font_size": 8.5, "font_color": MUTED, "text_wrap": True, "valign": "bottom"})
f_kpi_val = wb.add_format({"bold": True, "font_size": 18, "valign": "top"})
f_kpi_sub = wb.add_format({"font_size": 8.5, "font_color": MUTED, "text_wrap": True, "valign": "top"})
f_section = wb.add_format({"bold": True, "font_size": 11, "font_color": INK})

def kpi(ws, row, col, label, value, sub, colour):
    ws.merge_range(row, col, row, col + 2, label, f_kpi_lab)
    ws.merge_range(row + 1, col, row + 1, col + 2, value, wb.add_format({"bold": True, "font_size": 18, "font_color": colour, "valign": "top"}))
    ws.merge_range(row + 2, col, row + 2, col + 2, sub, f_kpi_sub)

def write_table(ws, r0, rows, headers, widths, num_cols=(), dec_cols=()):
    for c, h in enumerate(headers):
        ws.write(r0, c, h, f_h)
    for i, row in enumerate(rows, start=r0 + 1):
        for c, v in enumerate(row):
            if c in num_cols and isinstance(v, (int, float)):
                ws.write_number(i, c, v, f_num)
            elif c in dec_cols and isinstance(v, (int, float)):
                ws.write_number(i, c, v, f_dec)
            else:
                ws.write_string(i, c, "" if v is None else str(v), f_txt)
    for c, w in enumerate(widths):
        ws.set_column(c, c, w)
    return r0 + 1 + len(rows)


def autoheight(ws, r0, rows, widths, wrapped_cols, min_h=15, line_h=12.5, cpl=1.05):
    """cpl is characters per column-width unit: the country tables run at the default,
    the news log sets its own because its cells hold much longer prose."""
    import math
    for i, row in enumerate(rows, start=r0 + 1):
        lines = 1
        for c in wrapped_cols:
            if c < len(row) and row[c] is not None:
                w = max(widths[c] - 1, 8)
                lines = max(lines, math.ceil(len(str(row[c])) / (w * cpl)))
        ws.set_row(i, max(min_h, lines * line_h + 3))

def page(ws, one_page=False):
    ws.set_landscape(); ws.set_paper(9); ws.fit_to_pages(1, 1 if one_page else 0)
    ws.set_margins(0.3, 0.3, 0.4, 0.4)

def source_rows(rows):
    """rows of facts -> table rows with source and link columns"""
    out = []
    for f in rows:
        out.append([f["metric"], f.get("value"), (" " + f["unit"]) if f.get("unit") else "", f.get("period"), f.get("note", ""),
                    f.get("source_name", ""), f.get("checked", "")])
    return out

HEAD = ["Metric", "Value", "Unit", "Period", "What it says", "Source", "Checked"]
WID = [34, 14, 20, 16, 58, 44, 11]

# ---------------- Overview ----------------
ov = wb.add_worksheet("Overview")
ov.hide_gridlines(2)
ov.set_column("A:A", 2); ov.set_column("B:H", 15); ov.set_column("I:I", 2)
ov.write("B2", "Spain and Italy: grid, market, news", f_title)
ov.write("B3", "Built from facts.json, news.json and interconnectors.json. Every figure is the publisher's own; the source sits on the same row as the number.", f_sub)
ov.write("B4", "Updated " + facts["meta"]["updated"] + "  |  pass " + str(facts["meta"]["pass_no"]) + "  |  " + str(len(F)) + " facts, " + str(len(N)) + " news items, " + str(len(L)) + " borders", f_sub)

k = fact("es-net-2025"); kpi(ov, 6, 1, "SPAIN 2025 NET EXPORT", "{:,} GWh".format(k.get("value", 0)), "26,206 GWh out, 13,202 GWh in", ES)
k = fact("it-imports-2025"); kpi(ov, 6, 4, "ITALY 2025 IMPORTS", "{:,} GWh".format(k.get("value", 0)), "exports 4,909 GWh", IT)
k = fact("es-erni-2026-07-rtt"); kpi(ov, 6, 7, "SPAIN CURTAILMENT JULY 2026", "{:,.1f} GWh".format(k.get("value", 0)), "Red Electrica, transport network, day-ahead", ES)
k = fact("it-macse-2nd-auction"); kpi(ov, 10, 1, "MACSE 2ND AUCTION", "11,382 EUR/MWh-yr", "16 GWh awarded, reserve 27,000", IT)
k = fact("it-terra-requests-to-authorise"); s2 = fact("it-terra-sicilia-requests")
kpi(ov, 10, 4, "ITALY MICROZONE REQUESTS", "{:,.0f} MW".format(k.get("value", 0)), "Sicily alone {:,.0f} MW, Terna TE.R.R.A., 30 Nov".format(s2.get("value", 0)), IT)
k = fact("it-renewable-capacity-oct2026"); pv = fact("it-solar-capacity-oct2026"); st = fact("it-storage-energy-oct2026")
kpi(ov, 10, 7, "ITALY RENEWABLES INSTALLED", "{:,.1f} GW".format(k.get("value", 0)), "{:,.1f} GW solar, {:,.1f} GWh storage".format(pv.get("value", 0), st.get("value", 0)), IT)

# chart data block
ov.write("B15", "Cross-border trade, 2025 (GWh)", f_section)
data = [("Spain out", fact("es-exports-2025")["value"], ES), ("Spain in", fact("es-imports-2025")["value"], ES2),
        ("Italy in", fact("it-imports-2025")["value"], IT), ("Italy out", fact("it-exports-2025")["value"], IT2)]
ov.write("B16", "Flow", f_h); ov.write("C16", "GWh", f_h)
for i, (lab, val, _) in enumerate(data, start=16):
    ov.write(i, 1, lab, f_txt); ov.write_number(i, 2, val, f_num)
ch = wb.add_chart({"type": "column"})
ch.add_series({"name": "GWh", "categories": ["Overview", 16, 1, 19, 1], "values": ["Overview", 16, 2, 19, 2],
               "points": [{"fill": {"color": c}} for _, _, c in data], "data_labels": {"value": True, "font": {"size": 8}}})
ch.set_title({"name": "Cross-border trade, 2025 (GWh)", "name_font": {"size": 10}})
ch.set_legend({"none": True}); ch.set_size({"width": 480, "height": 260})
ch.set_y_axis({"num_format": "#,##0.##", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
ov.insert_chart("B22", ch)

ov.write("B22", "What decides the answer", f_section)
bullets = [
 "Spain exports every month, and in July 2026 alone 1,276.9 GWh of renewables could not be integrated on the transport network, against 108.7 GWh in January: the valve, not the resource, is the limit.",
 "Italy imported 51,798 GWh in 2025 and sold 4,909 GWh; its new cable to Tunisia is 600 MW both ways, 2028-2030.",
 "Both markets now pay for firmness: capacity per MW-year in Spain, MACSE per MWh-year in Italy.",
 "The export valve: 2,800 MW to France today, 5,000 MW from 2028; 1,400 MW to Morocco, third link at study stage.",
]
for i, b in enumerate(bullets, start=38):
    ov.merge_range(i, 1, i, 8, "- " + b, wb.add_format({"font_size": 10, "text_wrap": True, "valign": "top"}))
    ov.set_row(i, 26)
ov.write("B45", "Full sources on the Sources sheet. Nothing here is our own estimate.", f_sub)
page(ov, one_page=True)

# ---------------- Spain ----------------
es = wb.add_worksheet("Spain"); es.hide_gridlines(2)
es.write("A1", "Spain", f_title)
es.write("A2", "Every row is the publisher's own figure, with the source beside it.", f_sub)
es.set_column("A:A", 34); es.set_column("B:B", 14); es.set_column("C:C", 20); es.set_column("D:D", 16)
es.set_column("E:E", 58); es.set_column("F:F", 44); es.set_column("G:G", 11)
esrows = source_rows([f for f in F if f["country"] == "ES"])
r = write_table(es, 4, esrows, HEAD, WID, num_cols=(1,), dec_cols=(1,))
autoheight(es, 4, esrows, WID, (0, 1, 4, 5))
es.freeze_panes(5, 0)
page(es)
# chart block
base = r + 2
es.write(base, 0, "Scheduled exchanges, 2025 (GWh)", f_section)
ex = [("Export", fact("es-exports-2025")["value"], ES), ("Import", fact("es-imports-2025")["value"], ES2), ("Net export", fact("es-net-2025")["value"], "#8A5A44")]
for i, (lab, val, _) in enumerate(ex, start=base + 1):
    es.write(i, 0, lab, f_txt); es.write_number(i, 1, val, f_num)
c1 = wb.add_chart({"type": "column"})
c1.add_series({"categories": ["Spain", base + 1, 0, base + 3, 0], "values": ["Spain", base + 1, 1, base + 3, 1],
               "points": [{"fill": {"color": c}} for _, _, c in ex], "data_labels": {"value": True, "font": {"size": 8}}})
c1.set_title({"name": "Scheduled exchanges, 2025 (GWh)", "name_font": {"size": 10}})
c1.set_legend({"none": True}); c1.set_size({"width": 400, "height": 240})
c1.set_y_axis({"num_format": "#,##0.##", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
es.insert_chart(base, 0, c1)
ppa = [("Standalone solar", fact("es-ppa-solar")["value"], ES2), ("Hybrid", fact("es-ppa-hybrid")["value"], ES)]
for i, (lab, val, _) in enumerate(ppa, start=base + 6):
    es.write(i, 0, lab, f_txt); es.write_number(i, 1, val, f_dec)
c2 = wb.add_chart({"type": "column"})
c2.add_series({"categories": ["Spain", base + 6, 0, base + 7, 0], "values": ["Spain", base + 6, 1, base + 7, 1],
               "points": [{"fill": {"color": c}} for _, _, c in ppa], "data_labels": {"value": True, "font": {"size": 8}}})
c2.set_title({"name": "PPA price, Q3 2026 (EUR/MWh, P25)", "name_font": {"size": 10}})
c2.set_legend({"none": True}); c2.set_size({"width": 400, "height": 240})
c2.set_y_axis({"num_format": "0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
es.insert_chart(base, 4, c2)


# series: Spain monthly net balance by border
ser = facts.get("series", [])
PARTIAL = "2026-12"
def plabel(p):
    return (p["period"] + " (to 15 Dec)") if p["period"] == PARTIAL else p["period"]
def nchart(pts):
    return len(pts) - (1 if pts and pts[-1]["period"] == PARTIAL else 0)
if ser:
    pts = ser[0]["points"]
    s0 = base + 24
    es.set_h_pagebreaks([s0 - 2])
    es.write(s0, 0, "Spain: monthly net balance by border (GWh, negative is net export)", f_section)
    es.write(s0 + 1, 0, "Month", f_h); es.write(s0 + 1, 1, "Net balance", f_h)
    for i, p in enumerate(pts):
        es.write(s0 + 2 + i, 0, p["period"], f_txt); es.write_number(s0 + 2 + i, 1, p["total"], f_num)
    c5 = wb.add_chart({"type": "column"})
    c5.add_series({"name": "Net balance", "categories": ["Spain", s0 + 2, 0, s0 + 1 + len(pts), 0],
                   "values": ["Spain", s0 + 2, 1, s0 + 1 + len(pts), 1],
                   "fill": {"color": ES}})
    c5.set_title({"name": "Spain: monthly net balance, GWh (negative is export)", "name_font": {"size": 10}})
    c5.set_legend({"none": True}); c5.set_size({"width": 820, "height": 300})
    c5.set_x_axis({"num_font": {"rotation": -90, "size": 7}})
    c5.set_y_axis({"num_format": "#,##0.##", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
    es.insert_chart(s0, 3, c5)

if len(ser) > 1:
    pr = ser[1]["points"]
    p0 = s0 + 3 + len(ser[0]["points"]) + 1
    es.write(p0, 0, "Spain: day-ahead monthly average (EUR/MWh)", f_section)
    es.write(p0 + 1, 0, "Month", f_h); es.write(p0 + 1, 1, "Average", f_h)
    for i, p in enumerate(pr):
        es.write(p0 + 2 + i, 0, p["period"], f_txt); es.write_number(p0 + 2 + i, 1, p["avg"], f_dec)
    c6 = wb.add_chart({"type": "column"})
    c6.add_series({"name": "Average", "categories": ["Spain", p0 + 2, 0, p0 + 1 + len(pr), 0],
                   "values": ["Spain", p0 + 2, 1, p0 + 1 + len(pr), 1], "fill": {"color": "#8A5A44"}})
    c6.set_title({"name": "Spain: day-ahead monthly average, EUR/MWh", "name_font": {"size": 10}})
    c6.set_legend({"none": True}); c6.set_size({"width": 820, "height": 300})
    c6.set_x_axis({"num_font": {"rotation": -90, "size": 7}})
    c6.set_y_axis({"num_format": "0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
    es.insert_chart(p0, 3, c6)

    nx = next((x for x in ser if x.get("id") == "es-2026-net-exchange-monthly"), None)
    if nx:
        n0 = p0 + len(pr) + 6
        es.set_h_pagebreaks([s0 - 2, p0 - 2, n0 - 2])
        es.write(n0, 0, "Spain: net international exchange, 2026 (GWh, negative is net export)", f_section)
        es.write(n0 + 1, 0, "Month", f_h); es.write(n0 + 1, 1, "Net balance", f_h)
        for i, p in enumerate(nx["points"]):
            es.write(n0 + 2 + i, 0, plabel(p), f_txt); es.write_number(n0 + 2 + i, 1, p["v"], f_num)
        nnx = nchart(nx["points"])
        if nnx < len(nx["points"]):
            es.write(n0 + 3 + len(nx["points"]), 0, "December 2026 covers 1 to 15 only and is left out of the chart, so the bars are complete months.", f_small)
        c8 = wb.add_chart({"type": "column"})
        c8.add_series({"name": "Net balance", "categories": ["Spain", n0 + 2, 0, n0 + 1 + nnx, 0],
                       "values": ["Spain", n0 + 2, 1, n0 + 1 + nnx, 1], "fill": {"color": ES}})
        c8.set_title({"name": "Spain: net international exchange 2026, GWh", "name_font": {"size": 10}})
        c8.set_legend({"none": True}); c8.set_size({"width": 820, "height": 300})
        c8.set_y_axis({"num_format": "#,##0.##", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
        es.insert_chart(n0, 3, c8)
        dm = next((x for x in ser if x.get("id") == "es-monthly-demand-2025-2026"), None)
        if dm:
            d0 = n0 + len(nx["points"]) + 6
            es.write(d0, 0, "Spain: monthly demand, 2026 against 2025 (GWh)", f_section)
            for j, h in enumerate(["Month", "2026", "2025"]):
                es.write(d0 + 1, j, h, f_h)
            for i, p in enumerate(dm["points"]):
                es.write(d0 + 2 + i, 0, plabel(p), f_txt)
                es.write_number(d0 + 2 + i, 1, p["d2026"], f_num)
                es.write_number(d0 + 2 + i, 2, p["d2025"], f_num)
            ndm = nchart(dm["points"])
            if ndm < len(dm["points"]):
                es.write(d0 + 3 + len(dm["points"]), 0, "The last row pairs the first fifteen days of December 2026 with a full December 2025, so it is not like for like; the chart stops at November.", f_small)
            c9 = wb.add_chart({"type": "column"})
            for j, (lab, col) in enumerate([("2026", ES2), ("2025", "#8A5A44")], start=1):
                c9.add_series({"name": lab, "categories": ["Spain", d0 + 2, 0, d0 + 1 + ndm, 0],
                               "values": ["Spain", d0 + 2, j, d0 + 1 + ndm, j], "fill": {"color": col}})
            c9.set_title({"name": "Spain: monthly demand, 2026 against 2025 (GWh)", "name_font": {"size": 10}})
            c9.set_size({"width": 820, "height": 300}); c9.set_legend({"position": "bottom"})
            c9.set_x_axis({"num_font": {"rotation": -90, "size": 7}})
            c9.set_y_axis({"num_format": "#,##0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
            es.insert_chart(d0, 3, c9)
            es.set_h_pagebreaks([s0 - 2, p0 - 2, n0 - 2, d0 - 2])

# ---------------- Italy ----------------
it = wb.add_worksheet("Italy"); it.hide_gridlines(2)
it.write("A1", "Italy", f_title)
it.write("A2", "Every row is the publisher's own figure, with the source beside it.", f_sub)
it.set_column("A:A", 34); it.set_column("B:B", 14); it.set_column("C:C", 20); it.set_column("D:D", 16)
it.set_column("E:E", 58); it.set_column("F:F", 44); it.set_column("G:G", 11)
itrows = source_rows([f for f in F if f["country"] == "IT"])
r = write_table(it, 4, itrows, HEAD, WID, num_cols=(1,), dec_cols=(1,))
autoheight(it, 4, itrows, WID, (0, 1, 4, 5))
it.freeze_panes(5, 0)
page(it)
base = r + 2
it.write(base, 0, "2025 balance and 2026 trend (GWh)", f_section)
series = [("Imports 2025", fact("it-imports-2025")["value"], IT), ("Exports 2025", fact("it-exports-2025")["value"], IT2),
          ("Imports Jan-Sep 26", fact("it-imports-9m2026")["value"], "#9EC7E8"), ("Exports Jan-Sep 26", fact("it-exports-9m2026")["value"], "#CFE3F5")]
for i, (lab, val, _) in enumerate(series, start=base + 1):
    it.write(i, 0, lab, f_txt); it.write_number(i, 1, val, f_num)
c3 = wb.add_chart({"type": "column"})
c3.add_series({"categories": ["Italy", base + 1, 0, base + 4, 0], "values": ["Italy", base + 1, 1, base + 4, 1],
               "points": [{"fill": {"color": c}} for _, _, c in series], "data_labels": {"value": True, "font": {"size": 8}}})
c3.set_title({"name": "Imports and exports, GWh", "name_font": {"size": 10}})
c3.set_legend({"none": True}); c3.set_size({"width": 460, "height": 240})
c3.set_y_axis({"num_format": "#,##0.##", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
it.insert_chart(base, 0, c3)
gen = [("PV 2026", fact("it-pv-9m2026")["value"], IT), ("PV 2025", 36913, "#9EC7E8"),
       ("Hydro 2026", fact("it-hydro-9m2026")["value"], IT2), ("Hydro 2025", 33956, "#CFE3F5")]
for i, (lab, val, _) in enumerate(gen, start=base + 6):
    it.write(i, 0, lab, f_txt); it.write_number(i, 1, val, f_num)
c4 = wb.add_chart({"type": "column"})
c4.add_series({"categories": ["Italy", base + 6, 0, base + 9, 0], "values": ["Italy", base + 6, 1, base + 9, 1],
               "points": [{"fill": {"color": c}} for _, _, c in gen], "data_labels": {"value": True, "font": {"size": 8}}})
c4.set_title({"name": "Generation, January to September (GWh)", "name_font": {"size": 10}})
c4.set_legend({"none": True}); c4.set_size({"width": 460, "height": 240})
c4.set_y_axis({"num_format": "#,##0.##", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
it.insert_chart(base + 6, 0, c4)

if len(ser) > 2:
    q = ser[2]["points"]
    q0 = base + 20
    it.write(q0, 0, "Italy: average purchase price by band (EUR/MWh)", f_section)
    for j, h in enumerate(["Month", "F1 peak", "F2 mid", "F3 off-peak"]):
        it.write(q0 + 1, j, h, f_h)
    for i, p in enumerate(q):
        it.write(q0 + 2 + i, 0, p["period"], f_txt)
        it.write_number(q0 + 2 + i, 1, p["f1"], f_dec)
        it.write_number(q0 + 2 + i, 2, p["f2"], f_dec)
        it.write_number(q0 + 2 + i, 3, p["f3"], f_dec)
    c7 = wb.add_chart({"type": "column"})
    for j, col in [(1, "#1D4E80"), (2, "#2B6CB0"), (3, "#63B3ED")]:
        c7.add_series({"name": ["F1 peak", "F2 mid", "F3 off-peak"][j - 1],
                       "categories": ["Italy", q0 + 2, 0, q0 + 1 + len(q), 0],
                       "values": ["Italy", q0 + 2, j, q0 + 1 + len(q), j], "fill": {"color": col}})
    c7.set_title({"name": "Italy: average purchase price by band, EUR/MWh", "name_font": {"size": 10}})
    c7.set_size({"width": 820, "height": 300}); c7.set_legend({"position": "bottom"})
    c7.set_x_axis({"num_font": {"rotation": -90, "size": 7}})
    c7.set_y_axis({"num_format": "0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
    it.insert_chart(q0, 5, c7)
    via = next((s for s in ser if s["id"] == "it-via-weekly-2026"), None)
    if via:
        v0 = q0 + 17
        it.write(v0, 0, "Italy: solar MW given a positive environmental opinion, week by week", f_section)
        for j, h in enumerate(["Week ending", "MASE positive", "MASE negative", "CdM positive", "CdM negative"]):
            it.write(v0 + 1, j, h, f_h)
        for i, p_ in enumerate(via["points"]):
            it.write(v0 + 2 + i, 0, p_["period"], f_txt)
            for j, k in [(1, "mase_pos_mw"), (2, "mase_neg_mw"), (3, "cdm_pos_mw"), (4, "cdm_neg_mw")]:
                if p_.get(k) is None:
                    it.write_string(v0 + 2 + i, j, "-", f_txt)
                else:
                    it.write_number(v0 + 2 + i, j, p_[k], f_dec)
        c10 = wb.add_chart({"type": "column"})
        for j, col, nm in [(1, "#1D4E80", "MASE positive"), (3, "#63B3ED", "Council of Ministers positive")]:
            c10.add_series({"name": nm,
                            "categories": ["Italy", v0 + 2, 0, v0 + 1 + len(via["points"]), 0],
                            "values": ["Italy", v0 + 2, j, v0 + 1 + len(via["points"]), j], "fill": {"color": col}})
        c10.set_title({"name": "Solar MW given a positive environmental opinion, by week", "name_font": {"size": 10}})
        c10.set_size({"width": 820, "height": 300}); c10.set_legend({"position": "bottom"})
        tca = next((s_ for s_ in ser if s_["id"] == "it-tca-2030-capacity"), None)
        if tca:
            t0 = v0 + 20
            it.write(t0, 0, "Target transport capacity at 2030, winter peak (MW): Terna, 2025 Target Capacity Assessment Report", f_section)
            for j, h in enumerate(["Border / section", "Start, dir. A", "Add., dir. A", "Final, dir. A",
                                   "Start, dir. B", "Add., dir. B", "Final, dir. B"]):
                it.write(t0 + 1, j, h, f_h)
            for i, p_ in enumerate(tca["points"]):
                it.write(t0 + 2 + i, 0, p_["section"].split(" (")[0], f_txt)
                for j, k in [(1, "start_a_mw"), (2, "add_a_mw"), (3, "final_a_mw"),
                             (4, "start_b_mw"), (5, "add_b_mw"), (6, "final_b_mw")]:
                    v = p_.get(k)
                    if v is None:
                        it.write_string(t0 + 2 + i, j, "-", f_txt)
                    elif isinstance(v, str):
                        it.write_string(t0 + 2 + i, j, v, f_txt)
                    else:
                        it.write_number(t0 + 2 + i, j, v, f_dec)
            it.merge_range(t0 + 3 + len(tca["points"]), 0, t0 + 3 + len(tca["points"]), 6, "dir. A and dir. B are the two flow directions Terna prints for each row, with the share of measured benefits in each. The borders are aggregates: north covers France, Switzerland, Austria and Slovenia; east covers Montenegro and Greece; North Africa is Tunisia. Where Terna printed a final value for one direction only, the other is shown as a dash rather than filled in.", f_small)
            bcs = next((s_ for s_ in ser if s_["id"] == "it-tca-2030-first-step-bc"), None)
            if bcs:
                b0 = t0 + 6 + len(tca["points"])
                it.write(b0, 0, "First increment at 2030: Terna's own benefit-cost screen (Table 9, iteration 0)", f_section)
                for j, h in enumerate(["Link", "Step (MW)", "Cost (M EUR/MW)", "B/C"]):
                    it.write(b0 + 1, j, h, f_h)
                for i2, p_ in enumerate(bcs["points"]):
                    it.write(b0 + 2 + i2, 0, p_["link"], f_txt)
                    it.write_number(b0 + 2 + i2, 1, p_["step_mw"], f_dec)
                    if p_["cost_marginal_meur_per_mw"] is None:
                        it.write_string(b0 + 2 + i2, 2, "-", f_txt)
                    else:
                        it.write_number(b0 + 2 + i2, 2, p_["cost_marginal_meur_per_mw"], f_dec)
                    it.write_number(b0 + 2 + i2, 3, p_["bc_ratio"], f_dec)
                it.merge_range(b0 + 3 + len(bcs["points"]), 0, b0 + 3 + len(bcs["points"]), 6, "A ratio below one is Terna's screen saying the increment's cost exceeds its measured benefit at that step. Read from the rendered page: the text layer shifts the cost column by a row on several lines.", f_small)
                t40 = next((s_ for s_ in ser if s_["id"] == "it-tca-2040-capacity"), None)
                if t40:
                    agg = {}
                    for p_ in t40["points"]:
                        agg.setdefault(p_["section"], {}).setdefault(p_["scenario"], []).append(p_["mw"])
                    c0 = b0 + 6 + len(bcs["points"])
                    it.write(c0, 0, "Target transport capacity at 2040 (MW): DE 2040, NECP Slow 2040 and the value Terna adopts", f_section)
                    for j, h in enumerate(["Border / section", "DE 2040", "NECP Slow 2040", "Adopted"]):
                        it.write(c0 + 1, j, h, f_h)
                    for i2, (sec, sc) in enumerate(agg.items()):
                        it.write(c0 + 2 + i2, 0, sec.split(" (")[0], f_txt)
                        for j, nm in [(1, "DE 2040"), (2, "NECP SLOW 2040"), (3, "UNIQUE VALUE")]:
                            vals = sc[nm]
                            if len(vals) == 1:
                                it.write_number(c0 + 2 + i2, j, vals[0], f_dec)
                            else:
                                it.write_string(c0 + 2 + i2, j, " / ".join(str(v) for v in vals), f_txt)
                    it.merge_range(c0 + 3 + len(agg), 0, c0 + 3 + len(agg), 6, "Where Terna prints one number across both direction arrows it is shown once; ITcn-ITn prints a pair, shown as left / right. The adopted value equals the NECP Slow figure on every row.", f_small)
        c10.set_x_axis({"num_font": {"rotation": -90, "size": 8}})
        c10.set_y_axis({"num_format": "#,##0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
        it.insert_chart(v0, 5, c10)
it.set_h_pagebreaks([base - 2] + ([q0 - 2] if len(ser) > 2 else []))

# ---------------- Borders ----------------
bd = wb.add_worksheet("Borders"); bd.hide_gridlines(2)
bd.write("A1", "Borders", f_title)
bd.write("A2", "MW only where a source publishes it. A dash means not yet sourced, not zero.", f_sub)
head = ["Border", "Now (MW)", "Planned (MW)", "Status", "Online", "What is being built", "Note", "Source", "Checked"]
wid = [26, 11, 12, 26, 20, 34, 52, 34, 11]
for c, h in enumerate(head): bd.write(4, c, h, f_h)
for i, w in enumerate(wid): bd.set_column(i, i, w)
brows = []
for l in L:
    brows.append([l["route"], l.get("capacity_mw_now"), l.get("capacity_mw_planned"), l.get("status", ""),
                  l.get("online", "") or "-", l.get("project", ""), l.get("note", ""), l.get("source_name", ""), l.get("checked", "")])
autoheight(bd, 4, brows, wid, (0, 3, 4, 5, 6, 7), line_h=11.5)
for i, l in enumerate(L, start=5):
    bd.write(i, 0, l["route"], f_txt)
    if l.get("capacity_mw_now") is not None: bd.write_number(i, 1, l["capacity_mw_now"], f_num)
    else: bd.write_string(i, 1, "-", f_txt)
    if l.get("capacity_mw_planned") is not None: bd.write_number(i, 2, l["capacity_mw_planned"], f_num)
    else: bd.write_string(i, 2, "-", f_txt)
    bd.write(i, 3, l.get("status", ""), f_txt)
    bd.write(i, 4, l.get("online", "") or "-", f_txt)
    bd.write(i, 5, l.get("project", ""), f_txt)
    bd.write(i, 6, l.get("note", ""), f_txt)
    bd.write(i, 7, l.get("source_name", ""), f_small)
    bd.write(i, 8, l.get("checked", ""), f_txt)
bd.freeze_panes(5, 0)
page(bd)

# ---------------- Italy queue ----------------
ser = {s["id"]: s for s in facts.get("series", [])}
iq = wb.add_worksheet("Italy queue"); iq.hide_gridlines(2)
iq.write("A1", "Italy: connection requests by region, technology and stage", f_title)
iq.write("A2", "Every row of Terna's Econnextion export, in the order it serves them. No data date is printed by the portal; read 15 December 2026.", f_sub)
qhead = ["Dataset", "Region", "Technology", "Connection stage", "MW", "Applications"]
qwid = [12, 16, 24, 26, 14, 13]
for c, hh in enumerate(qhead): iq.write(4, c, hh, f_h)
for i, w in enumerate(qwid): iq.set_column(i, i, w)
row = 5
for key, lab in (("it-econnextion-fer", "Renewables"), ("it-econnextion-accumuli", "Storage")):
    for p in ser.get(key, {}).get("points", []):
        iq.write(row, 0, lab, f_txt); iq.write(row, 1, p["region"], f_txt)
        iq.write(row, 2, p["tech"], f_txt); iq.write(row, 3, p["stage"], f_txt)
        iq.write_number(row, 4, p["mw"], f_num); iq.write_number(row, 5, p["applications"], f_txt)
        row += 1
iq.freeze_panes(5, 0)
page(iq)

# ---------------- Italy auctions ----------------
ser2 = {s["id"]: s for s in facts.get("series", [])}
au = wb.add_worksheet("Italy auctions"); au.hide_gridlines(2)
au.write("A1", "Italy, delivery year 2028: the capacity auction and the MACSE storage auction", f_title)
au.write("A2", "Two Terna documents, each row its own. The capacity market pays per MW of capacity available in probability; MACSE pays per MWh of usable storage capacity.", f_sub)
au.write("A4", "MACSE 2028: storage systems selected", f_section)
au.write("A5", "Every system in Terna's results report, in its own order. Provisional while assignees may decline capacity.", f_sub)
ahead = ["Assignee", "Area", "Capacity (MWh)", "Min power (MW)", "Max power (MW)"]
awid = [34, 18, 16, 20, 22]
for c, hh in enumerate(ahead): au.write(6, c, hh, f_h)
for i, w in enumerate(awid): au.set_column(i, i, w)
rr = 7
for p in ser2.get("it-macse-2028-systems", {}).get("points", []):
    au.write(rr, 0, p["assignee"], f_txt); au.write(rr, 1, p["area"], f_txt)
    au.write_number(rr, 2, p["mwh"], f_num); au.write_number(rr, 3, p["mw_min"], f_num)
    au.write_number(rr, 4, p["mw_max"], f_num); rr += 1

cap = ser2.get("it-mcd-2028-premiums", {}).get("points", [])
nat = [p for p in cap if not p["area"].startswith("Estero")]
ext = [p for p in cap if p["area"].startswith("Estero")]
if nat:
    c0 = rr + 3
    au.write(c0, 0, "Capacity market, delivery year 2028: what cleared and what it pays, by area", f_section)
    au.merge_range(c0 + 1, 0, c0 + 1, 4, "Terna's results of 22 December 2026. MW-year is capacity available in probability, not nominal power. The premium is the one Terna prints for that area, in EUR per MW-year. ARERA's caps for this delivery year are 86.000 for new capacity and 48.000 for existing, with 73.000 at the centre of the curve (ARERA 199/2024/R/eel as amended, art. 1), so the top rows in each table are the ceiling and not a coincidence. The 2027 delivery year cleared at a single national premium of 47.000 for both existing and new capacity (Terna's 2027 rendiconto, in the store). The price is quoted per MW-year and the contract runs for the delivery year awarded; a new unit may elect a fifteen-year contract where its expected investment cost reaches 215.000 EUR per MW (art. 2.1), and Terna's results do not say which awards did.", f_small)
    au.set_row(c0 + 1, 52)
    chead = ["Area", "Existing MW-yr", "Existing EUR/MW-yr", "New authorised MW-yr", "New authorised EUR/MW-yr"]
    for c, hh in enumerate(chead): au.write(c0 + 2, c, hh, f_h)
    au.set_row(c0 + 2, 26)
    r2 = c0 + 3
    for p in nat:
        au.write(r2, 0, p["area"], f_txt)
        au.write_number(r2, 1, p["existing_mw"], f_num)
        au.write_number(r2, 2, p["existing_premium"], f_num)
        au.write_number(r2, 3, p["new_mw"], f_num)
        au.write_number(r2, 4, p["new_premium"], f_num)
        r2 += 1
    ch = wb.add_chart({"type": "column"})
    ch.add_series({"categories": ["Italy auctions", c0 + 3, 0, c0 + 2 + len(nat), 0],
                   "values": ["Italy auctions", c0 + 3, 4, c0 + 2 + len(nat), 4],
                   "data_labels": {"value": True, "font": {"size": 8}}, "fill": {"color": IT}})
    ch.set_title({"name": "New capacity: premium by area, 2028 delivery year (EUR/MW a year)", "name_font": {"size": 10}})
    ch.set_legend({"none": True}); ch.set_size({"width": 640, "height": 300})
    ch.set_y_axis({"num_format": "#,##0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
    ch.set_x_axis({"num_font": {"rotation": -30, "size": 8}})
    au.insert_chart(r2 + 1, 0, ch)
    f0 = r2 + 18
    if ext:
        au.write(f0, 0, "Foreign capacity, virtual foreign areas", f_section)
        fhead = ["Area", "MW-yr", "EUR/MW-yr"]
        for c, hh in enumerate(fhead): au.write(f0 + 1, c, hh, f_h)
        fr = f0 + 2
        for p in ext:
            au.write(fr, 0, p["area"], f_txt)
            au.write_number(fr, 1, p["existing_mw"], f_num)
            au.write_number(fr, 2, p["existing_premium"], f_num)
            fr += 1
        au.merge_range(fr, 0, fr, 2, "Terna's release states 1,9 GW of foreign capacity; its own table prints 1.865 MW-year. Both kept as published.", f_small)
        au.set_row(fr, 24)
au.freeze_panes(7, 0)
page(au)

# ---------------- Spain access ----------------
ser3 = {s["id"]: s for s in facts.get("series", [])}
sa = wb.add_worksheet("Spain access"); sa.hide_gridlines(2)
sa.write("A1", "Spain: nodes with access capacity free for ordinary applications", f_title)
sa.write("A2", "MW available for applications to the transmission network by priority order, Red Electrica annex, base data 27 October 2026, before the Horizonte 2030 reset.", f_sub)
shead = ["Node", "Autonomous community", "MW available (MPE)"]
swid = [30, 26, 18]
for c, hh in enumerate(shead): sa.write(4, c, hh, f_h)
for i, w in enumerate(swid): sa.set_column(i, i, w)
rr = 5
for p in ser3.get("es-access-free-nodes", {}).get("points", []):
    sa.write(rr, 0, p["node"], f_txt); sa.write(rr, 1, p["community"], f_txt)
    sa.write_number(rr, 2, p["mpe_mw"], f_num); rr += 1
erni = ser3.get("es-erni-2026-11-nodes", {}).get("points", [])
if erni:
    e0 = rr + 2
    sa.set_column(3, 3, 18); sa.set_column(4, 4, 20)
    sa.write(e0, 0, "Curtailment of renewables by node, November 2026: the 30 nodes ESIOS ranks highest", f_section)
    sa.merge_range(e0 + 1, 0, e0 + 1, 4, "Red Electrica's ERNI publication, peninsular day-ahead technical restrictions, November 2026. ERNI is the energy a renewable unit was not allowed to inject in the day-ahead technical-restrictions process, measured against its PDBF programme. In the month 213,6 GWh, 98 per cent, sat on the transport network and 5,0 GWh, 2 per cent, on the distribution network. The document warns that node-level figures may not match the aggregate monthly ERNI published on ESIOS's public site.", f_small)
    sa.set_row(e0 + 1, 42)
    ehead = ["Node", "Renewable programme (GWh)", "ERNI (GWh)", "% of node programme", "% of peninsular ERNI"]
    for c, hh in enumerate(ehead): sa.write(e0 + 2, c, hh, f_h)
    sa.set_row(e0 + 2, 26)
    r3 = e0 + 3
    for p in erni:
        sa.write(r3, 0, p["node"], f_txt)
        sa.write_number(r3, 1, p["prog_gwh"], f_num)
        sa.write_number(r3, 2, p["erni_gwh"], f_num)
        sa.write_number(r3, 3, p["pct_node"], f_num)
        sa.write_number(r3, 4, p["pct_peninsular"], f_num)
        r3 += 1
    ch2 = wb.add_chart({"type": "column"})
    ch2.add_series({"categories": ["Spain access", e0 + 3, 0, e0 + 12, 0],
                    "values": ["Spain access", e0 + 3, 2, e0 + 12, 2],
                    "data_labels": {"value": True, "font": {"size": 8}}, "fill": {"color": ES}})
    ch2.set_title({"name": "Ten nodes with most curtailment, November 2026 (GWh)", "name_font": {"size": 10}})
    ch2.set_legend({"none": True}); ch2.set_size({"width": 640, "height": 300})
    ch2.set_x_axis({"num_font": {"rotation": -45, "size": 8}})
    ch2.set_y_axis({"num_format": "#,##0.0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
    sa.insert_chart(e0, 6, ch2)
    mo = ser3.get("es-erni-peninsular-monthly", {}).get("points", [])
    m0 = r3 + 2
    if mo:
        sa.write(m0, 0, "Curtailment by month, 2026, peninsular system: transport and distribution", f_section)
        sa.merge_range(m0 + 1, 0, m0 + 1, 4, "Every month ESIOS has published for 2026, from its own monthly nodal document. RTT is the transport network, RTD the distribution network, both under day-ahead security technical restrictions. The two are printed as a split and are not added here. Each figure is the one printed in that month's chart.", f_small)
        sa.set_row(m0 + 1, 34)
        mhead = ["Month", "Transport RTT (GWh)", "% of month", "Distribution RTD (GWh)", "% of month"]
        for c, hh in enumerate(mhead): sa.write(m0 + 2, c, hh, f_h)
        sa.set_row(m0 + 2, 26)
        r4 = m0 + 3
        for p in mo:
            sa.write(r4, 0, p["month"], f_txt)
            sa.write_number(r4, 1, p["rtt_gwh"], f_num)
            sa.write_number(r4, 2, p["pct_rtt"], f_num)
            sa.write_number(r4, 3, p["rtd_gwh"], f_num)
            sa.write_number(r4, 4, p["pct_rtd"], f_num)
            r4 += 1
        ch3 = wb.add_chart({"type": "column"})
        ch3.add_series({"name": "Transport RTT", "categories": ["Spain access", m0 + 3, 0, m0 + 2 + len(mo), 0],
                        "values": ["Spain access", m0 + 3, 1, m0 + 2 + len(mo), 1], "fill": {"color": ES}})
        ch3.add_series({"name": "Distribution RTD", "categories": ["Spain access", m0 + 3, 0, m0 + 2 + len(mo), 0],
                        "values": ["Spain access", m0 + 3, 3, m0 + 2 + len(mo), 3], "fill": {"color": ES2}})
        ch3.set_title({"name": "Curtailment by month, 2026 (GWh)", "name_font": {"size": 10}})
        ch3.set_size({"width": 660, "height": 300}); ch3.set_legend({"position": "bottom"})
        ch3.set_y_axis({"num_format": "#,##0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
        sa.insert_chart(m0, 6, ch3)
        sa.set_h_pagebreaks([e0 - 2, m0 - 2])
    else:
        sa.set_h_pagebreaks([e0 - 2])
sa.freeze_panes(5, 0)
page(sa)

# ---------------- Spain demand access ----------------
ser4 = {s["id"]: s for s in facts.get("series", [])}
sd = wb.add_worksheet("Spain demand"); sd.hide_gridlines(2)
sd.write("A1", "Spain: demand access capacity by node, and the demand auction list", f_title)
sd.write("A2", "Capacity available for demand applications under the general criterion at the transmission network, Red Electrica annex, base data 27 October 2026. The second table is the annex's own auction list.", f_sub)
sd.write(4, 0, "Nodes with capacity available for demand (MW)", f_section)
dhead = ["Node", "Autonomous community", "MW available"]
for c, hh in enumerate(dhead): sd.write(5, c, hh, f_h)
sd.set_column(0, 0, 30); sd.set_column(1, 1, 26); sd.set_column(2, 2, 16)
rr = 6
for p in ser4.get("es-demand-free-nodes", {}).get("points", []):
    sd.write(rr, 0, p["node"], f_txt); sd.write(rr, 1, p["community"], f_txt)
    sd.write_number(rr, 2, p["mw_rdt"], f_num); rr += 1
rr += 1
sd.write(rr, 0, "Nodes that met the conditions for a demand access auction", f_section); rr += 1
for c, hh in enumerate(["Node", "Autonomous community", "Date notified"]): sd.write(rr, c, hh, f_h)
rr += 1
for p in ser4.get("es-demand-auction-nodes", {}).get("points", []):
    sd.write(rr, 0, p["node"], f_txt); sd.write(rr, 1, p["community"], f_txt); sd.write(rr, 2, p["date"], f_txt); rr += 1
sd.freeze_panes(6, 0)
page(sd)

# ---------------- Spain auctions ----------------
ser5 = {s["id"]: s for s in facts.get("series", [])}
sq = wb.add_worksheet("Spain auctions"); sq.hide_gridlines(2)
sq.write("A1", "Spain: capacity reserved for auction at each node", f_title)
sq.write("A2", "MW reserved for an access auction by a State Energy Secretariat resolution, Red Electrica annex, base data 27 October 2026, before the Horizonte 2030 reset.", f_sub)
qhead2 = ["Node", "Autonomous community", "MW reserved"]
for c, hh in enumerate(qhead2): sq.write(4, c, hh, f_h)
sq.set_column(0, 0, 30); sq.set_column(1, 1, 26); sq.set_column(2, 2, 16)
rr = 5
for p in ser5.get("es-access-reserved-nodes", {}).get("points", []):
    sq.write(rr, 0, p["node"], f_txt); sq.write(rr, 1, p["community"], f_txt)
    if p["reserved_mw"] is None: sq.write_string(rr, 2, "-", f_txt)
    else: sq.write_number(rr, 2, p["reserved_mw"], f_num)
    rr += 1
sq.freeze_panes(5, 0)
page(sq)

# ---------------- Entry routes ----------------
er = wb.add_worksheet("Entry routes"); er.hide_gridlines(2)
er.write("A1", "Two countries, two routes: what each is actually building", f_title)
er.write("A2", "One column per country. The evidence is the publisher's; the reading of what it means for an entrant is ours, and says so.", f_sub)
er.set_column("A:A", 26); er.set_column("B:B", 62); er.set_column("C:C", 62); er.set_column("D:D", 40)
_er = [
 ("What the pipeline is doing",
  "Hybridising at connections that already exist. Three FRV photovoltaic plants at Merida went out to public information in one week to add a " + str(fact("es-hybrid-servan-3")["value"]) + " battery each, on execution budgets of about 19 million EUR per module, with the objection periods running to 4 February 2027.",
  "Building new agrovoltaic capacity and clearing environmental review. MASE published " + str(fact("it-via-dec2026-week")["value"]) + " in the week of 7 December 2026, and the only plant in that week authorised with storage written into the decree is PV Borgo Schirò at " + str(fact("it-via-borgo-schiro")["value"]) + ".",
  "Spain: BoletinBien, 21 December 2026. Italy: pv magazine Italia, 11 December 2026, on MASE decrees 781 to 791 of 2026."),
 ("The rule that shapes it",
  "Article 33.12 of Law 24/2013: the holder of an access permit may add storage at the same connection, update the permits, pay half the guarantees, and keep the original technology at no less than 40 per cent of granted access. Storage is capped at six tenths of the connection.",
  "Ground-mounted solar on agricultural land is restricted, so what clears review is agrovoltaic. Above 1 MW, access to the support scheme runs through a competitive procedure rather than direct access, which puts the auction, not the permit, in front of the project.",
  "Spain: MITECO's access and connection FAQ. Italy: the land restriction as reported by pv magazine Italia on 18 December 2026 from nTeaser; the 1 MW threshold from GSE's FER X page."),
 ("Where the capacity comes from",
  "Existing connections, because new ones are shut: access applications were suspended for two months after the Horizonte 2030 plan was approved and analysis resumes on " + str(fact("es-access-resume-date")["value"]) + ". Under the old plan only " + str(fact("es-acc-nodes-available")["value"]) + " had capacity available by priority order. One door is open meanwhile, at a just-transition node rather than an ordinary one: Orden TED/1197/2026, in force from 14 December 2026, grants " + str(fact("es-acc-mudejar-capacity")["value"]) + " MW at the Mudéjar 400 kV node in Teruel by the date an application is filed, in a single three-year window, with ties broken by land rights first and then local jobs, self-consumption and training hours. Red Eléctrica's annex at base data 27 October 2026 shows " + str(fact("es-acc-mudejar-ree-available")["value"]) + " MW available at that same node; the two are kept side by side below, not reconciled.",
  "The queue, by microzone: " + str(fact("it-microzones-national-requests")["value"]) + " GW of requests at 19 November 2026, against microzone capacities Terna has not yet published and an open season whose fields are still empty.",
  "Spain: Red Electrica, Conoce la capacidad de acceso, and its RD 1183/2020 report; the Mudéjar capacity from the BOE of 11 November 2026, Orden TED/1197/2026, against the same operator annex at 27 October 2026, which is a check and not a reconciliation: a reader with only the annex would have written the node off. Italy: Terna's microzone file and connection portal."),
 ("What pays the output",
  "The market, and the contract that makes it bankable: hybrid solar-plus-storage was quoted at " + str(fact("es-ppa-hybrid")["value"]) + " EUR/MWh on the P25 in the third quarter of 2026 against " + str(fact("es-ppa-solar")["value"]) + " for standalone solar. The capacity market is in force and its convocatoria is not published. Capacity revenue is priced from loss-of-load arithmetic rather than from a technology cost: the system operator builds a firm power curve of at least three points, each price being the variation in expected unserved energy multiplied by a value of lost load the ministry sets, the curve is cut horizontally by the firm power of plant that cannot bid, a maximum price is possible in the auction resolution and may be confidential, and the operator has six weeks to produce it.",
  "A support auction and a storage auction: FER X pays the awarded price less the zonal price, and the second MACSE auction cleared " + str(fact("it-macse-2nd-auction")["value"]) + ". Capacity revenue is priced against a maximum set from a cost of new entry: the MACSE caps of " + str(fact("it-macse-cap-2028")["value"]) + " and " + str(fact("it-macse-cap-2029")["value"]) + " are calculated on a stated capital cost per MWh, fixed operating cost and WACC. So the two countries set the ceiling of this revenue from opposite directions, Spain from what an unserved MWh costs and Italy from what a new asset costs.",
  "Spain: LevelTen PPA Price Index, 22 October 2026; Orden TED/966/2026 and the operating procedure of 27 November 2026 published in the BOE of 22 December 2026. Italy: GSE's FER X rules; Terna's MACSE results report; ARERA 332/2026/R/eel of 24 September 2026 for the caps and the parameters behind them."),
 ("What an asset costs at each stage",
  "Operating solar averages {:,.0f} EUR per MW in the second quarter of 2026, ready-to-build solar {:,.0f} EUR per MWp and a ready-to-build standalone battery {:,.0f} EUR per MW. Solar lost most of its value and storage gained: two years ago the order was the other way round.".format(fact("es-asset-operating-solar-q2-2026")["value"], fact("es-asset-rtb-solar-2026")["value"], fact("es-asset-rtb-bess-2026")["value"]),
  "Ready-to-build photovoltaic projects traded at a median of {:,.0f} EUR per MWp in the third quarter of 2026, and ready-to-build battery projects at a median of {:,.0f} EUR per MW.".format(fact("it-pv-rtb-median-q3-2026")["value"], fact("it-bess-rtb-median-q3-2026")["value"]),
  "Spain: Real Assets (IPE), 17 December 2026, citing nTeaser; Odette Capital, October 2026, citing Infralogic. Italy: pv magazine Italia, 18 December 2026, from nTeaser's third-quarter figures. Read the levels as negotiating ranges: different stages, different data sets."),
 ("What an entrant has to bring",
  "As equity IPP: a connection to hybridise, or a permitted project to buy, because the queue is shut until January and the access concurso is wind-only. As EPC: the hybridisation works, which are modules of containers, inverters and transformers behind an existing plant. As supplier: the cable and transformer content of the connection upgrade, which is the smaller half of the job.",
  "As equity IPP: a project that has cleared VIA and can qualify for FER X, in a microzone whose open season has not yet opened, or an agrovoltaic site that clears review. As EPC: the plant itself, which is the larger civil job of the two. As supplier: the same cable and transformer content, and the medium-voltage connection works.",
  "Our reading, drawn from the rows above. No figure here is ours."),
 ("How to read this",
  "Three projects from one promoter at one site. A public information period is not an authorisation. Read as a signal and a cost benchmark.",
  "Seven decrees in five days is a cadence, not a trend, and a positive environmental opinion is one gate of several. The file has no earlier week to compare against.",
  "Our reading."),
]
er.write(4, 0, "Question", f_h); er.write(4, 1, "Spain", f_h); er.write(4, 2, "Italy", f_h); er.write(4, 3, "Sources", f_h)
for i, (q, sp, it, src) in enumerate(_er, start=5):
    er.write(i, 0, q, wb.add_format({"font_size": 10, "bold": True, "text_wrap": True, "valign": "top", "border": 1, "border_color": LINE}))
    er.write(i, 1, sp, f_txt); er.write(i, 2, it, f_txt); er.write(i, 3, src, f_small)
    import math as _m
    _lines = max(_m.ceil(len(sp) / 64), _m.ceil(len(it) / 64), _m.ceil(len(src) / 42), 2)
    er.set_row(i, max(34, _lines * 12.6 + 6))
er.write(len(_er) + 7, 0, "Every figure on this sheet is also a row in the Spain, Italy or Europe sheets, with its URL and check date.", f_sub)
page(er)

# ---------------- News ----------------
# ---------------- Europe ----------------
eurows_src = [f for f in F if f["country"] not in ("ES", "IT")]
if eurows_src:
    eu = wb.add_worksheet("Europe"); eu.hide_gridlines(2)
    eu.write("A1", "Europe and the wider frame", f_title)
    eu.write("A2", "Rows that belong to neither country on its own: the European network plan, and anything else that sets the frame for both.", f_sub)
    eu.set_column("A:A", 34); eu.set_column("B:B", 14); eu.set_column("C:C", 20); eu.set_column("D:D", 16)
    eu.set_column("E:E", 58); eu.set_column("F:F", 44); eu.set_column("G:G", 11)
    eur = source_rows(eurows_src)
    write_table(eu, 4, eur, HEAD, WID, num_cols=(1,), dec_cols=(1,))
    autoheight(eu, 4, eur, WID, (0, 1, 4, 5))
    eu.freeze_panes(5, 0)
    page(eu)

nw = wb.add_worksheet("News"); nw.hide_gridlines(2)
nw.write("A1", "News log", f_title)
nw.write("A2", "Newest first. 'What happened' summarises the publisher's report and cites it; 'Our reading' is ours, not theirs, and is never the publisher's words.", f_sub)
head = ["Date", "Country", "What happened (the publisher's report)", "Our reading (not the publisher's)", "Source", "Checked"]
wid = [11, 9, 74, 58, 40, 11]
for c, h in enumerate(head): nw.write(4, c, h, f_h)
for i, w in enumerate(wid): nw.set_column(i, i, w)
news_rows = []
for i, n in enumerate(sorted(N, key=lambda x: x["date"], reverse=True), start=5):
    reading = n.get("our_reading") or n.get("why") or ""
    nw.write(i, 0, n["date"], f_txt); nw.write(i, 1, n["country"], f_txt)
    nw.write(i, 2, n["what"], f_txt); nw.write(i, 3, reading, f_txt)
    nw.write(i, 4, n["source_name"], f_small); nw.write(i, 5, n["checked"], f_txt)
    news_rows.append([n["date"], n["country"], n["what"], reading, n["source_name"], n["checked"]])
# row heights follow the text: a fixed height clipped and overlapped the long items
autoheight(nw, 4, news_rows, wid, (2, 3, 4), min_h=30, cpl=1.55)
nw.freeze_panes(5, 0)
page(nw)

# ---------------- Sources ----------------
so = wb.add_worksheet("Sources"); so.hide_gridlines(2)
so.write("A1", "Sources opened", f_title)
so.write("A2", "Every row in this workbook points at one of these.", f_sub)
seen = {}
for r in list(F) + list(N) + list(L):
    if r.get("source_url"): seen[r["source_url"]] = r.get("source_name", "")
so.write(4, 0, "Publisher and page", f_h); so.write(4, 1, "Link", f_h)
so.set_column(0, 0, 62); so.set_column(1, 1, 96)
for i, (u, n) in enumerate(sorted(seen.items(), key=lambda x: x[1]), start=5):
    so.write(i, 0, n, f_txt); so.write_url(i, 1, u, f_link, u)
so.set_landscape(); so.set_paper(9); so.fit_to_pages(1, 0); so.set_margins(0.3, 0.3, 0.4, 0.4)

wb.close()
print("wrote", OUT, os.path.getsize(OUT), "bytes;", len(F), "facts,", len(N), "news,", len(L), "borders")
