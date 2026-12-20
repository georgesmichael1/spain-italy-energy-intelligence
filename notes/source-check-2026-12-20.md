# Source check, 20 December 2026

Written 20 December 2026. This is a re-verification pass, not a research pass: nothing new was added to the store. The rule applied is the one set on 18 December. Take a sample of what is already in the file, open each source again, and treat a figure that no longer matches its source as the finding rather than quietly correcting it.

## What was checked

The sixteen distinct source addresses behind every fact row and news item whose check date is 18 December 2026 or later, which is the material added in passes 167 to 173. Each was fetched with a browser user agent. Where the source is a PDF, the text was extracted and the specific figure the row carries was searched for, not just the document's presence.

## What came back

| # | Source | Response | Result |
| --- | --- | --- | --- |
| 1 | https://www.ree.es/es/sala-de-prensa/actualidad/nota-de-prensa-interconexiones/2026/07/espana-y-portugal-inauguran-la-nueva-interconexion | 200 HTML | reproduced: the July 2026 inauguration note is still there |
| 2 | https://www.lavoripubblici.it/documenti2026/lvpb3/regole-operative-fer-x-definitivo.pdf | 200 PDF | opens, but it is a different text from the one three rows cite; see below |
| 3 | https://www.gse.it/servizi-per-te/news/fer-x-definitivo-istruzioni-e-chiarimenti-per-le-procedure-competitive | 403 | refused to a script, as GSE always is; opens for a reader |
| 4 | https://www.greenreport.it/images/news/pdf/MASE.UDCM_DECRETI_MINISTRO_R_.0000291.08-09-2026_DM_Saturazione.pdf | 200 PDF | reproduced: the 150% test, the microzones and the thirty-day notice are all present |
| 5 | https://www.miteco.gob.es/content/dam/miteco/es/energia/files-1/es-ES/Participacion/Documents/anexos/aeip-om-concurso-acceso-eolicos/Propuesta%20de%20Orden%20de%20Concursos%20de%20Acceso%20Eolicos.pdf | 200 PDF | reproduced: wind only and scored, as the store says |
| 6 | https://www.gse.it/servizi-per-te/fonti-rinnovabili/fer-x-definitivo/bandi | 403 | refused to a script; opens for a reader |
| 7 | https://download.terna.it/terna/Rendiconto_EsitiMacse2029_definitivi_8df4bab78e49957.pdf | 200 PDF | reproduced: 10.925 Sardegna, 12.145 Sicilia, 11.467 Sicilia weighted average |
| 8 | https://www.terna.it/en/electric-system/publications/operators-news/detail/pubblicazione-esiti-definitivi-asta | 200 HTML | opens but serves a page shell; the notice is not in the response |
| 9 | https://www.boe.es/buscar/pdf/2020/BOE-A-2020-17278-consolidado.pdf | 200 PDF | reproduced: 40 EUR/kW, three-month silence, five-year life |
| 10 | https://www.gse.it/documenti_site/Documenti%20GSE/Servizi%20per%20te/FERX%20DEFINITIVO/DECRETO%20DIRETTORIALE_93_02-10-2026.pdf | 403 | refused to a script; opens for a reader |
| 11 | https://my.terna.it/_api/knowledgearticles(42b8393a-388f-f111-8076-3833c5bffef3)/terna_file/$value | 200 PDF | reproduced: 270 and 410 thousand per km at 132-150 kV, 760 at 380 kV, 2.350 and 3.280 for the switchyards |
| 12 | https://www.arera.it/fileadmin/allegati/docs/26/332-2026-R-eel.pdf | 200 PDF | reproduced: 189.790, 4.486, 8,2%, 27.000 |
| 13 | https://www.pv-magazine.it/2026/12/18/nteaser-contratto-fer-x-aggiunge-fino-a-20-000-e-mwp-per-progetti-fotovoltaici-in-sviluppo/ | 200 HTML | reproduced: 109.300, 20.000, 40.200 |
| 14 | https://www.arera.it/fileadmin/allegati/docs/26/301-2026-I-efr.pdf | 200 PDF | reproduced: 162 and 7,5 GWh, 640 and 347,5, 64, 107 |
| 15 | https://www.pv-magazine.com/2026/12/19/storage-takes-center-stage-in-italy/ | 200 HTML | reproduced: 19 GWh, 7 GWh, 137 GW, 50 GWh, written on the page with non-breaking spaces |
| 16 | https://www.lavoripubblici.it/news/incentivi-fer-x-esclusione-gse-titoli-autorizzativi-39355 | 200 HTML | reproduced: sentenza 19628 of 11 December 2026 |

Thirteen of the sixteen answer a script. The three that do not are all on gse.it, which refuses scripted requests and opens for a reader; that is the same finding as the link audit in pass 24 and it is not new. Every figure that could be searched for was found in the document that carries it. No figure in the store changed as a result of this pass.

## Two things that will not reproduce as cited

Neither is a wrong number. Both are a weakness in how a reader would check the row.

**The Terna operators-news page is a shell.** The address cited for the publication of the definitive MACSE auction results returns a 200 and a page frame, and the notice itself is not in the response. The underlying document, Terna's own results report, does open and does carry the three prices, so the row stands; what fails is the secondary citation. Anyone following that link with a script gets nothing, and the browser renders it only because it runs the site's own JavaScript.

**The mirror of the FER X operative rules is not the text three rows cite.** Three rows on the ranking and the settlement of the FER X contract cite GSE's own PDF of the operative rules, Parte A. That PDF refuses a script, so it was re-read from the lavoripubblici mirror used since pass 153. The mirror's cover is dated 7 August 2026, and its text contains the coefficient mechanic and the reference to article 7 of the decree, but not the two numbers the store quotes: the 30% cap on the zonal coefficient in the ordinary procedure, the 20% cap in the NZIA one, and the settlement formula that pays the awarded price less the zonal price. So either the mirror is an earlier draft of the rules or it is a different annex, and in either case those passages are not in it. The figures themselves are not contradicted. The settlement formula is stated in GSE's own awarded-prices page, read on 20 December 2026, which says in terms that GSE pays the difference between the awarded price and the greater of zero and the day-ahead price of the zone where the plant sits. The two caps are not in anything else the store holds.

What to do about it: open GSE's Parte A PDF in a browser, find the three passages, and record them with their page numbers. Until then those rows are as strong as the earlier reading and no stronger, and this note is the record of that.

## The rest of the register, checked the same day

The FER X first-procedure ranking is not published: GSE's bandi page lists the three participation bandi of the first procedure and no ranking, and the ten-working-day window from the 17 December close runs to about 31 December. No second-procedure bando. MITECO's December operator report still answers with the 46,788-byte error page behind a browser user agent. The BOE for 18 and 19 December carries nothing on the capacity market or on the access concursos. GME's band-price listing still stops at November 2026. Terna's own listing of its monthly reports, read in the browser, gives 31 October 2026 as the newest, so November's PUN and demand stay open. None of these moved.

## Resolved the same evening, pass 175

The second finding above is closed and the rows were right. The lavoripubblici file read since pass 153 is a draft of the operative rules dated 7 August 2026 on its cover. The annex approved with director's decree n. 119 of 11 November 2026 sits at a different address on the same site, https://www.lavoripubblici.it/documenti2026/lvpb4/dd-mase-11112026-119-allegato-1.pdf, 114 pages, cover dated 3 November 2026. In it:

- page 57 writes the ranking price for the ordinary procedure as POC = POF + min(0,3 x PES; CZM), and for the NZIA procedure as POC,NZIA = POF + min(0,2 x PES; CZM) - 0,05 x POF x CAFLEX - 0,05 x POF x CAVETT;
- page 85 defines the differential as the difference between the awarded price and the zonal price of the energy (PZ);
- page 15 carries the worked example behind the nominal-power definition, 9.000 modules of 500 W counting as 4.500,000 kW.

With the full annex in hand the other rows taken from the operative rules were re-checked too, and all reproduce: the 0,95, 1 and 0,9 gradation coefficients, the 0,73 for partial hydro refurbishment, the 900 and 1.420 EUR per kW conventional costs, the 5% provisional bond, the 95% admissible quota and the capitalisation bands. Thirteen rows in all. The lesson is the one worth keeping: a mirror is not a source, and the date on its cover is the tell.
