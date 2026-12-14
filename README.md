# Spain and Italy: grid, market and news, with a source on every figure

Built for an IPP that works early to mid development in solar, batteries, or both. The store grows every half hour through the night of 13 December 2026. Each pass adds only what it verified against a source it opened, and leaves the rest as an open question.

## How it is organised

- `facts.json`: one row per published figure. Metric, value, unit, period, the publisher, the URL, the date we checked it. No row is our own sum, estimate or projection. Where a number would need adding or dividing published figures, the inputs are kept and the number is not stated.
- `news.json`: what happened, in our words, with publisher, URL and check date, and one line on why it matters.
- `interconnectors.json`: each border, capacity in MW where a source publishes it, what is being built, and when it is due. A blank capacity means not yet sourced, not zero.
- `index.html`: the web dashboard. It reads the three files above, so it updates as the store grows.
- `tools/make_workbook.py` and `spain-italy-energy.xlsx`: the same store as an Excel workbook, one sheet per country plus Borders, News and Sources, with charts that read the cells. Built by running the script; the workbook itself is sent as a file because GitHub's web upload refuses binary files from this session.

## The three questions

### 1. Do they export electricity, and to whom

**Spain exports, and has done for four years.** In 2025, 26,206 GWh was scheduled for export and 13,202 GWh for import, a net export balance of 13,004 GWh, 27.8% above 2024 and the 50th consecutive month of net exports since November 2021. The balance with Portugal, Morocco and Andorra was export-oriented every month of 2025; with France it was export-oriented in January to May and in November (Red Eléctrica, provisional data as of January 2026).

**The Portuguese border is now Spain's biggest valve.** After the 400 kV Pontevedra-Viana do Castelo link was inaugurated on 2 July 2026, capacity with Portugal is 4,200 MW out and 3,500 MW in, larger than the 2,800 MW with France (Red Eléctrica). October 2026 shows what that means: 911.09 GWh imported and 2,752.18 GWh exported, a net export of 1,841.09 GWh, with a net import from France (+504.32) and net exports to Portugal (-1,777.78) and Morocco (-545.46) (Red Eléctrica, Boletín mensual octubre 2026).

**Italy imports, heavily.** In 2025 it took 51,798 GWh from abroad and sold 4,909 GWh, against demand of 311,324 GWh (Terna 2025 Annual Report). In January to September 2026 imports rose 6.9% to 41,582 GWh while exports fell 19.3% to 2,935 GWh (Terna monthly report, September 2026). In September 2026, 44% of imports came from France and 36% from Switzerland; 35% of exports went to Switzerland and 24% to Greece.

**Italy now measures the queue by microzone.** On 19 November 2026 Terna published the first division of the transmission grid into microzones, regional or sub-regional, under the methodology approved by MASE in decree 291 of 8 September 2026. Every municipality sits in exactly one microzone, and the open seasons that allocate connection solutions are to run at least quarterly. The published map shows 97.76 GW of renewables and storage in operation, 45.15 GW authorised and 449.25 GW of requests nationally; Sicily, the only Italian zone with a large price premium, has eight microzones and 87.75 GW of requests against 7.27 GW in operation, while Lombardy has one microzone with 16.15 GW of requests against over 13 GW in operation (pv magazine Italia, 20 November 2026, reading Terna's map; mcTER News, 23 November 2026). Terna states that publishing the perimeters is not publishing the capacity still connectable: that comes in later phases, and a high volume of requests does not by itself prove a microzone is saturated. The 449.25 GW is a different cut from the 304.89 GW of renewable requests on Econnextion and is not added to it.

### 2. Is building there and exporting elsewhere a real option

**The export valve is the interconnector, and it is narrow.** Spain's export capacity to France is 2,800 MW today, rising to 5,000 MW when the Bay of Biscay link (2 x 1,000 MW) is commissioned in 2028 (INELFE). Its second valve, Morocco, is 1,400 MW, and the third link that would take it to 2,100 MW is still at study stage with a 2030 horizon and no start date (The North Africa Post, 19 November 2026; El Confidencial Digital, 2 December 2026). Meanwhile 2.5 TWh was curtailed in Spain in the first half of 2026 alone (pv magazine, 29 October 2026). A megawatt built to export is a megawatt waiting for someone else's cable.

**Italy's valve is built to import.** On ARERA's table (2023, the latest year it publishes), Italy's import capacity is 11,235 MW against 5,665 MW of export capacity at winter peak, and the asymmetry runs through every border: France 4,485 MW in against 1,995 MW out, Switzerland 4,572 against 1,810.

**Italy's new valve points the other way.** ELMED, 600 MW both ways to Tunisia, is under construction for 2028-2030 (AIUS, 4 November 2026). It gives Sicilian generation a buyer and gives Tunisian generation a route into Italy. It does not create an export market for an Italian developer.

**So the money is in the domestic market, and the product is firmness.** Spain pays standalone solar EUR 30.93/MWh and hybrid solar-plus-storage EUR 48.00/MWh (LevelTen Q3 2026), and is standing up a capacity market that pays per MW-year. Italy pays batteries EUR 11,382/MWh-year for 15 years in MACSE, and pays solar EUR 56.825/MWh in FER-X.

**What the market pays now.** Spain's day-ahead average went from 75.73 EUR/MWh in October 2025 to 166.59 EUR/MWh in October 2026, with a monthly maximum of 324.72 and a minimum of -1.46 in October 2026 (Red Eléctrica market table). Italy's PUN averaged about 207.5 EUR/MWh in September 2026, up about 15% on the year, and the only zone with a real premium was Sicily at +18.4 EUR/MWh above the PUN, with the North at -2.9 (Terna). GME's band prices show the Italian curve month by month through 2026: peak hours ran from 107.17 EUR/MWh in May to 274.27 in November, off-peak from 105.30 in February to 225.05 in November. Different months and different measures, so Spain and Italy are not compared here.

**The queue is the asset, and it is measurable.** At 31 October 2026 Spain had 76.8 GW of wind, solar and hybrid in service, 71.3 GW more holding an access permit and not built, and 28.8 GW of requests in progress without a permit (Red Eléctrica). Terna held 108 GW of connection requests at September 2026 against about 2 GW ready to build (Terna 9M 2026), while its own connection portal shows 304.89 GW of renewable requests and 282.89 GW of storage requests at 31 October 2026 (Econnextion). Those two Italian figures are different measures and we have not reconciled them, so the Italian queue is a range until they are. In both countries the permit and the connection, not the module, are what a developer is really buying.

### 3. Where the highest gain sits for an IPP of our shape

Working answer, to be tested as the store grows:

- **Spain, before the first capacity auction.** The Commission authorised the scheme on 29 May 2026 with a budget of up to EUR 9,000m for 2026 to 2036, and the framework order TED/966/2026 has been in force since 17 September 2026 (BOE). What remains is the convocatoria for each auction, which fixes the price cap, the firmness coefficients, the technology quotas and the service period. Service runs 12 months for existing plant and up to 15 years for new investment, with up to five years between award and the start of service, or nine under an exceptional quota (BOE). The product to buy is a grid-secured solar position that can carry a battery under article 33.12 of Law 24/2013.
- **Italy, the permitted projects that won nothing.** MACSE's second auction on 24 November 2026 awarded 16 GWh at EUR 11,382/MWh-year against a EUR 27,000 reserve, with 67 GWh qualified and 43 GWh offered (Terna). Projects holding authorisations, a connection and no contract, facing a 2029 deadline, are the cheapest entry.
- **The risk that decides Spain.** Two decrees against permit speculation are in preparation (El País, 16 September 2025). If they land, a bought queue position loses value.

## How to read this, and what is not settled

- **The Spanish capacity market is in force, but no first-auction call is published.** Orden TED/966/2026 of 17 September 2026 created the mechanism; the convocatoria for the first auction is the missing piece. "Early 2027" is an expectation repeated in the trade press, not a date. No bid is open, and nothing here is an invitation or a timetable.
- **The Italian GME numbers are purchase-price averages across the three ARERA time bands.** A difference between the F1 and F3 averages in a month is a descriptive difference between two published averages. It is not a tradable spread, not a battery's net revenue, and not a zonal price.
- **The answer to the third question is a set of hypotheses, not a conclusion.** Before any of them is a route, four things have to be tested: hourly zonal spreads rather than monthly averages; round-trip efficiency and cycling cost against those spreads; whether the grid access a position carries can actually be used; and whether capacity, energy and ancillary revenues can be stacked under the rules that apply.

## What is not verified yet

- Italian border capacities are sourced but old: ARERA's table stops at 2023, so Italy's 11,235 MW of import capacity and 5,665 MW of export capacity are 2023 winter peaks, not today's. A current Terna figure is needed.
- Italy-Malta capacity: not in ARERA's table.
- Spain's 2026 year-to-date net exchange, from Red Eléctrica directly rather than a third-party series.
- Italian prices are in the store month by month as GME band prices (F1, F2, F3), not as a single PUN average, so they are not yet on exactly the same footing as the Spanish series.
- The convocatoria for the first Spanish capacity auction: price cap, firmness coefficients per technology, technology quotas, and the auction date.
- Which definition sits behind Terna's 108 GW of connection requests, against the 304.89 GW of renewable requests on its own portal.
- The connectable capacity per microzone: Terna has published the perimeters, not the capacity each microzone can still take, and says that comes in later phases. The per-region figures in the store come from pv magazine Italia's reading of Terna's map (20 November 2026), not from the portal opened directly, so the per-microzone table is the next thing to open.

## Log

- **Pass 9, 14 December 2026, 03:25 Cairo.** Italy's grid access is now allocated by microzone: Terna published the first microzone map of the transmission grid on 19 November 2026 under MASE decree 291 of 8 September 2026, with every municipality assigned to one microzone and open seasons at least quarterly. Added the published figures: 97.76 GW in operation, 45.15 GW authorised and 449.25 GW of requests nationally, Sicily eight microzones with 87.75 GW of requests against 7.27 GW in operation, Lombardy one microzone with 16.15 GW against over 13 GW. Kept Terna's own caution that perimeters are not connectable capacity. 71 facts, 18 news items.
- **Pass 8, 14 December 2026, 02:55 Cairo.** Terna's own connection portal opened: 304.89 GW of renewable requests, 282.89 GW of storage requests, 120.50 GW of consumption requests at 31 October 2026; solar PV 3,447 requests for 138.36 GW, and 234 PV projects for 10.78 GW at ready to build. Flagged the definition gap against the 108 GW in Terna's results presentation. 60 facts, 17 news items.
- **Pass 7b, 14 December 2026, 02:35 Cairo.** Added the "how to read this" cautions above: no Spanish convocatoria published, the Italian band differences are descriptive not tradable, and the third answer stays a set of hypotheses with the four tests named.
- **Pass 7, 14 December 2026, 02:20 Cairo.** The queue measured in both countries: Spain 76.8 GW in service, 71.3 GW permitted and unbuilt, 28.8 GW requested without a permit (Red Eléctrica, 31 October 2026); Italy 108 GW of connection requests against about 2 GW ready to build (Terna 9M 2026). New panel on the Overview page and a news item each. 57 facts, 16 news items.
- **Pass 6, 14 December 2026, 01:50 Cairo.** Read the capacity market order itself. Correction to what the store said: the framework order is published and in force since 17 September 2026; what is still missing is the convocatoria for each auction. Added from the order: service periods (12 months existing, up to 15 years new, 1 to 10 years demand), the lead time (5 years, or 9 under the exceptional quota), how firm power is counted, and the three auction models. 53 facts, 14 news items.
- **Pass 5, 14 December 2026, 01:20 Cairo.** Italian prices month by month from GME's own monthly PDFs: eleven months of 2026 by band, peak from 107.17 in May to 274.27 in November, off-peak from 105.30 in February to 225.05 in November. Charted on the Italy page and the Italy sheet. Borders sheet row heights fixed so the notes read. 48 facts, 13 news items.
- **Pass 4, 14 December 2026, 00:50 Cairo.** Prices added. Spain: thirteen months of day-ahead monthly averages from Red Eléctrica's own market workbook, charted on the Spain page and in the workbook, October 2026 at 166.59 EUR/MWh against 75.73 a year earlier. Italy: PUN at about 207.5 EUR/MWh in September 2026 and the full zonal spread table, where Sicily is the only large premium at +18.4. 47 facts, 12 news items.
- **Pass 3, 14 December 2026, 00:20 Cairo.** Italian border capacities added from ARERA's table, with the year stated because it stops at 2023: 11,235 MW of import capacity against 5,665 MW of export, so Italy's import valve is twice its export valve. The thirteen-month Spanish series is now charted on the Spain page and in the workbook. 44 facts.
- **Pass 2, 14 December 2026, 00:10 Cairo.** Red Eléctrica's own monthly exchange workbook opened: thirteen months of net balance by border, October 2025 to October 2026, now in facts.json as a series, plus October 2026 per-border rows. New: the Spain-Portugal link inaugurated 2 July 2026 takes that border to 4,200 MW out and 3,500 MW in, above the 2,800 MW with France. 36 facts, 10 news items.
- **Pass 1b, 13 December 2026, 23:50 Cairo.** Excel workbook added for reading the store offline, built from the same three JSONs: Overview, Spain, Italy, Borders, News, Sources. Generator committed as tools/make_workbook.py.
- **Pass 1, 13 December 2026, 23:40 Cairo.** Store created: 31 facts, 8 news items, 8 borders. Sources opened this pass: Red Eléctrica cross-border page, Terna 2025 Annual Report, Terna monthly report September 2026, INELFE Bay of Biscay page, The North Africa Post, AIUS, Energía Estratégica, LevelTen, pv magazine, GSE, MITECO, BOE and the Commission's OJ guidance carried over from the 13 December brief.
