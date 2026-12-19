# Source check, 19 December 2026: the FER X first-procedure bandos

The third pass of the re-verification, and the one that reaches the numbers that decide whether the Italian contract pays at all: the quotas and the exercise prices of the first FER X Definitivo procedure. All fifteen numbers in the store reproduce from GSE's own bandos, read on 19 December 2026 between 10:50 and 10:51 Cairo.

## What was read, and how

The three bando PDFs of the first competitive procedure, from GSE's own documents path:

- photovoltaic, PC_FTV_2026_01: https://www.gse.it/documenti_site/Documenti%20GSE/Servizi%20per%20te/FERX%20DEFINITIVO/Bandi/Bandi%20prima%20procedura%20competitiva/DM_FERX-Definitivo_BandoPC_PC_FTV_2026_01.pdf
- photovoltaic NZIA, PC_FTVNZIA_2026_01: same path, file DM_FERX-Definitivo_BandoPC_PC_FTVNZIA_2026_01.pdf
- wind, PC_EOL_2026_01: same path, file DM_FERX-Definitivo_BandoPC_PC_EOL_2026_01.pdf

A note on access, because it contradicts what this file says elsewhere: a plain request to gse.it is refused, but the agent's page-reading fetch returns the full text of these PDFs, about 11,500 characters for the photovoltaic bando. So the bandos are readable, and the earlier statement that they are not is a statement about one route to them rather than about the documents.

## Quotas, as printed

| Procedure | Minimum | Objective | Maximum |
| --- | --- | --- | --- |
| Photovoltaic | 210.000 MW | 350.000 MW | 3.500,000 MW |
| Photovoltaic NZIA | 90.000 MW | 150.000 MW | 252,412 MW |
| Wind | 100.000 MW | 1.400,399 MW | 1.400,399 MW |

All nine match the store exactly, including the wind procedure where the objective and the maximum are the same number and the NZIA maximum carries three decimals.

## Exercise prices, as printed

Prices updated for inflation to September 2026, in EUR/MWh:

| Technology | Lower | Exercise price | Upper |
| --- | --- | --- | --- |
| Photovoltaic (both procedures) | 68,470 | 84,271 | 100,071 |
| Wind | 73,737 | 89,538 | 100,071 |

All six match the store. The photovoltaic bando also states the rule the store carries separately: the percentage reduction offered applies to the upper exercise price to give the awarded price, while the zonal coefficients are applied only to form the ranking. That is the sentence the note `fer-x-windows.md` leans on, read here in GSE's words.

## What this does not check

The locational coefficients themselves, which the bandos say are built from the decree of 2 October 2026 n. 93 and from the latest monitoring data, and which the store records as not publishable in advance. And the ranking, which is not published: the procedure closed on 17 December and GSE has ten working days from the close.
