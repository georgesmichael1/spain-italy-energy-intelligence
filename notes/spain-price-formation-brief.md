# How the Spanish price is formed, and why the average is not what a solar plant gets

Written 16 December 2026. Mechanics from OMIE's own description of its market; figures from the publishers named beside them. Nothing is computed here.

## The structure

The Spanish market runs in three layers, as OMIE describes them: a day-ahead market, an intraday auction market, and an intraday continuous market. The day-ahead market is part of the Single Day-Ahead Coupling that has linked Spain to the rest of Europe since 2014, and its session is at 12:00 CET each day, setting prices and volumes for the twenty-four hours of the following day across every coupled country. OMIE is the only nominated electricity market operator in Spain and Portugal.

Within that session, bids are accepted on their economic merit, subject to the available interconnection capacity between price zones. Where interconnection is sufficient for the flow the bids imply, the price is the same in both zones; where the interconnection is maxed out, the algorithm gives a different price in each zone. That is market coupling, and it is the mechanism behind the Spanish-French price spread the store already carries for September 2026.

Two numbers frame all of it. The harmonised maximum clearing price for the Single Day-Ahead Coupling is +4,000 EUR/MWh and the minimum is -600 EUR/MWh in the MIBEL zone. Negative prices are therefore a design feature, not a malfunction.

## What happens after the auction

The day-ahead results are sent to the system operator for validation against technical viability, a process OMIE calls managing the system's technical limitations, and the results may be altered slightly to produce a viable daily programme. That is where the adjustment services live, and it is why a generator's revenue is not only the day-ahead price: Red Eléctrica reports that generators received 4,770 EUR million from adjustment services between 1 January and 30 November 2026, inside total system costs of 39,669 EUR million over the same period.

## What the published prices look like

The day-ahead monthly average was 166.59 EUR/MWh in October 2026, with a maximum of 324.72 and a minimum of -1.46 in the same month, against 75.73 EUR/MWh for October 2025 (Red Eléctrica, Boletín mensual octubre 2026). November 2026 averaged 167.89 EUR/MWh, with a highest daily average of 326.49 and a lowest of -0.5 (OMIE, via the news log).

Those two facts together are the whole argument. The average is high by recent Spanish standards, and the minimum is negative, which happens in the hours when supply runs past demand. In Spain those are the solar hours.

## Why the average is not the capture price

A solar plant does not sell at the monthly average. It sells in the hours it generates, and the published minima say what those hours are worth at the margin: -1.46 EUR/MWh in October 2026 and a lowest daily average of -0.5 in November. The average is set by the hours when gas is at the margin, and the Spanish fleet has 26,250 MW of combined cycle to be at the margin with (Red Eléctrica, installed capacity, 1 December 2026).

The market has already priced that gap into contracts. LevelTen's Q3 2026 index puts the P25 standalone solar PPA at 30.93 EUR/MWh and the hybrid solar-plus-storage PPA at 48.00 EUR/MWh, and the same index's companion reporting on curtailment, 2.5 TWh in the first half of 2026 which pv magazine describes as three times the first half of 2025, explains part of why a buyer will pay more for a product that shifts its output.

## What this means for a project

- The number to underwrite is the capture price in the plant's own hours, not the market average, and the published monthly minima are the cheapest available proxy for how bad those hours get.
- Storage is how a solar project defends that gap, which is why the hybrid product clears higher in the same index and why article 33.12 of Law 24/2013, allowing storage at an existing connection, matters more than another megawatt of panel.
- The adjustment-services layer is a second revenue line and it is large in aggregate, 4,770 EUR million to generators in eleven months, but it is paid for being available and for responding, not for generating.
- Negative prices do not mean the market is broken; the -600 EUR/MWh floor is a design parameter, and a plant without storage or a flexible contract simply absorbs those hours.

## Sources

- OMIE, Electricity market page (omie.es/en/mercado-de-electricidad), for the market structure, the 12:00 CET session, merit-order acceptance, market coupling, the system operator's technical-limitations process, and the +4,000 / -600 EUR/MWh harmonised clearing limits in MIBEL.
- Red Eléctrica, Boletín mensual octubre 2026, Mercados (XLSX), for the October 2026 and October 2025 day-ahead averages and the October maximum and minimum.
- Red Eléctrica, press note of 1 December 2026, for adjustment-service revenue to November 2026 and system costs.
- Red Eléctrica, Estructura de potencia instalada (apidatos), data updated 15 December 2026, for the combined-cycle fleet.
- LevelTen Energy, PPA Price Index Q3 2026, 22 October 2026, for the standalone and hybrid P25 prices.
- pv magazine, 29 October 2026, for curtailment of 2.5 TWh in the first half of 2026 and its comparison with the year before.
