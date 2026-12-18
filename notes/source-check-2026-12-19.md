# Source check, 19 December 2026: the price series

The second pass of the re-verification. On 18 December the figures behind the three answers were checked; this pass took the two price series, the numbers the revenue side of every route rests on, back to their sources. Both reproduced in full. Every number below was read from the publisher's own file on 19 December 2026 between 00:45 and 00:50 Cairo.

## Spain: day-ahead monthly average, maximum and minimum

Source: Red Eléctrica, Boletín mensual, Octubre 2026, Mercado eléctrico workbook, sheet `Dat_02`, table "Evolución del precio del mercado diario" with columns Precio máximo, Precio mínimo, Precio medio.
URL: https://www.ree.es/sites/default/files/11_PUBLICACIONES/Documentos/06-mercados-octubre-2026.xlsx
File served 200, 322,203 bytes, an Excel 2007+ workbook.

Thirteen months in the store, thirteen in the file. All thirty-nine numbers (average, maximum, minimum for each month) match. The store rounds the published average to two decimals; the file carries the full precision, for example October 2026 at 166.5858778523 against the store's 166.59. No month is out of place, no value is off.

## Italy: average purchase price by band

Source: GME, Prezzo medio di acquisto per fasce orarie, the monthly PDF for each month of 2026.
Listing: https://gme.mercatoelettrico.org/it-it/Home/Pubblicazioni/PrezzoMedioFasce
Files: https://gme.mercatoelettrico.org/Portals/0/Documents/it-IT/20260204PrezzomedioperfasceGennaio2026.pdf and the same pattern for each later month, the last being 20261201PrezzomedioperfasceNovembre2026.pdf. All eleven served 200, about 156 to 159 KB each.

Eleven months in the store, eleven in the files. All thirty-three numbers (F1, F2, F3 for each month) match exactly as printed. Each PDF also states the hours in the band, which the store does not carry: for example November 2026 has 231 hours in F1, 169 in F2 and 320 in F3.

The listing carries November 2026 as its newest entry, dated 1 December 2026, so December's bands are not published yet.

## Live state at the same hour, three checks

- Red Eléctrica's November bulletin is still not published: the file at the bulletin path, 06-mercados-noviembre-2026.xlsx, returns 404 while the October file opens. Spain's November day-ahead average therefore stays an open gap.
- GME's band listing, as above, stops at November.
- Terna's monthly report listing, https://www.terna.it/it/sistema-elettrico/pubblicazioni/rapporto-mensile, still stops at Rapporto mensile del 31/10/2026. Italy's November report, and with it Terna's own November PUN and the month's demand, is not published.

## What could not be re-checked, and why

The twenty-one regional queue rows in the store (operating, authorised, not yet authorised for each region, data to 30 November 2026). The route that works for the microzone level does not reach them: Terna's download-centre endpoint

https://dati.terna.it/api/sitecore/dati/downloadcenter/records?f=xlsx&filterDataset=Microzones&orderByColumn=DataRiferimento&orderByDir=desc&db=enti&pageSize=77

serves the seventy-seven microzone rows with the same three columns and no regional totals. On 19 December 2026 the same endpoint answered HTTP 500 to every region-level dataset name tried (Regions, Regioni, Region, Zones, Zone, Aree), so there is no file carrying the regional figures. Adding the microzones up would be our own arithmetic, which the rule forbids. The regional figures were read from the report's map card in an earlier pass and a re-check has to go back there.

## What this pass does not say

It says the numbers in the store match the files they cite, on the day of the check. It does not say the publishers will keep those files at those addresses: the 18 December pass found one dead English address at Red Eléctrica, and the GME PDF addresses embed the publication date, so they change every month.
