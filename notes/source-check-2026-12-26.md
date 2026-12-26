# Source check, 26 December 2026: the Spanish access counts

The Spanish access comparison rests on a handful of counts that came from the November operator report, read on 14 December 2026. They were re-read from the primary document this evening, and they reproduce.

## What reproduced exactly

The report is Red Electrica's Aportacion de informacion por el Operador del Sistema under Real Decreto 1183/2020, edition of 3 November 2026, base data 27 October 2026. Its summary table gives, in one row per subsystem and a total:

- 937 transmission nodes in total: 218 at 400 kV, 566 at 220 kV and 153 below 220 kV.
- 371 nodes with a State Energy Secretariat resolution convening a concurso: 369 peninsular, 2 Balearic, none in the Canaries.
- 41 nodes with access capacity available for applications by priority order: 26 peninsular, 6 Balearic, 9 Canary.
- 0 new nodes meeting the conditions for a concurso in this edition, and 0 that met them in the previous report.
- 319 zones of nodes sharing access capacity on the static criterion and 81 on the dynamic criterion, with 21 nodes treated as double busbars.

Every one of those figures is already in the store and none of them moved. That is the point of the check: the counts the access argument leans on are not a memory of a document, they are in it.

## What the re-read added, and one thing it caught

The report also records a completed access concurso with a figure: at the Meirama 220 kV just-transition node, all 408 MW available were awarded to the winning bidder by Orden TED/578/2026 of 29 May 2026, leaving nothing to be granted by order of application date. That row was already in the store, entered on 14 December, and the re-read confirms it rather than adding it.

What is genuinely new is the split the summary table carries and the store did not: the 937 nodes by subsystem, 760 peninsular, 78 Balearic and 99 Canary, with the 371 reserved nodes dividing 369, 2 and none, and the 41 nodes with capacity available dividing 26, 6 and 9. That is now a fact row, because the Balearic and Canary counts are small enough to matter when a developer is told the queue is a peninsular phenomenon.

The catch is worth recording: the first version of this pass added the Meirama row a second time under a new id, because the search meant to find it looked for the words in the wrong form. The duplicate was removed before anything was committed, and the workbook page was rendered and read, which is how it surfaced.

## What this does not check

The Excel workbook that accompanies the report, which carries the node-by-node capacities, was not opened; the counts above come from the report's own summary table. The December edition, which would carry base data around 27 November, is still unpublished: the file name redirects to the portal's 404 as at 26 December 2026. Nothing here re-checks the Italian side.
