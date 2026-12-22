# Review of every 1961–2002 hazardous-sector listing against the page scans (14 November 2026)

The *Directory of Colorado Manufacturers* (1961–2002 editions) was OCR'd and parsed. 10,586 parsed listings are classified as
hazardous-sector (Frickel & Elliott: SIC major groups **28** chemicals, **29** petroleum, **30** rubber & plastics, **33** primary
metals, **34** fabricated metals, **35** industrial machinery, **37** transportation equipment; NAICS 325, 324, 326, 331, 332, 333, 336
in 2002). They make up the 3,565 published hazardous sites. A scan check of 30 found 4 that were not hazardous at all (a code read
from a house number, a neighbour's code, a name keyword, an OCR digit misread) and 2 wrong house numbers. Your job: read each listing
of your chunk on the page image and record what is actually printed. Your output becomes a committed review file that the pipeline
applies, so every row changes the published data. Be exact. Decide from the page image only, never from outside knowledge.

Input: `/home/claude/review7/chunks/cNN.csv`, one row per listing: lid, year, source_volume, page, name, street, city, zip, sic,
sic_source, fe_sectors, tiles. `tiles` lists the image files of that page (`;`-separated; overlapping pieces of the one page, read
left-to-right, top-to-bottom). Rows are sorted by page: open the page's tiles once (Read tool) and decide all of its rows together.
Find each firm by its name (alphabetical within a town, under a town heading; in 1988–1992 editions the town heading also prints the
county). OCR names may be garbled; the street, zip and codes help you find the entry.

For each row write one output row (same order) to `/home/claude/review7/out/cNN_review.csv` with columns:
`lid, verdict, name_fix, street_fix, city_fix, sic_printed, hazardous, note`

- **verdict**: one of
  - `ok`: the entry is on the page and name, street and town are right (trivial OCR noise such as a dropped period, `+` for `&`,
    `0`/`O` in a word, is fine; name_fix/street_fix/city_fix stay empty).
  - `fix`: the entry is on the page but name, street or town is materially wrong: fill the field(s) that are wrong.
  - `not_found`: you cannot find this firm on the page or its tiles (say what you looked for in the note).
  - `not_listing`: the row is not a firm (a heading, a fragment, a mix of two entries that does not correspond to any one firm).
- **name_fix**: the firm name as printed, when the published name is missing words, carries words of another entry (`SKIS SONOCO
  PRODUCTS CO` → `SONOCO PRODUCTS CO`), is unreadable, or is another firm. Upper case as printed.
- **street_fix**: the firm's own street address as printed, whenever the house number or street differs from `street` in any digit or
  word (`375 S RARITAN` printed `2375 S RARITAN` → `2375 S RARITAN`; `12 W COLORADO AVE` printed `2802 1/2 W COLORADO AVE`). Print
  P O boxes as printed. If the entry prints a plant address and an office or owner address, use the firm's own plant address.
- **city_fix**: the town the entry is printed under (the town heading above it, or the town printed in the entry in 1988–2002),
  upper case, only when it differs from `city`. Exception: in the county sections a "DENVER" heading covers firms with Denver
  mailing addresses whose published `city` is the suburb of their zip (ARVADA, LAKEWOOD, AURORA, THORNTON, COMMERCE CITY,
  ENGLEWOOD...): leave city_fix empty for those (the zip decides the place).
- **sic_printed**: every industry code printed for THIS firm, `;`-separated, in printed order (e.g. `3079;2341`). Only the firm's own
  code lines — never a code from the entry above or below, never a house number, zip, phone or employment figure. In 2002 give the
  NAICS codes (6 digits) as printed. In the 1961, 1962 and 1966 editions no codes are printed: leave it empty and copy the printed
  product line(s) into the note.
- **hazardous**: `yes` if any printed code is in SIC major groups 28, 29, 30, 33, 34, 35 or 37 (NAICS 324, 325, 326, 331, 332, 333,
  336); `no` otherwise. In 1961/1962/1966 judge from the printed products: `yes` only if they clearly belong to those groups
  (chemicals, paints, plastics products, rubber products, metals, castings, metal fabrication, machinery, machine shop, vehicles and
  parts, aircraft); a product line naming another industry (meat products, printing, apparel, office supplies, pens and pencils,
  lumber) is `no`. For `not_found` / `not_listing` leave it empty.
- **note**: one short line: what you read (quote a few words), especially for every fix and every `no`.

Rules: a firm printed twice on the page is one entry; judge each row by the entry it stands for. If a row's name belongs to one entry
and its street/code to another, decide by the name (that is the firm), give that firm's own street and codes, and say so in the
note. Read-only everywhere except your output file and scratch under `/home/claude/review7/scratch/cNN/` (keep it tiny; delete when
done). Do not open any code. Validate before finishing: same number of rows and order as the input; verdict in the vocabulary;
hazardous in {yes,no,''}; every `no` and every fix has a note.
Final message (under 120 words): counts per verdict, counts of hazardous yes/no, and any systematic pattern (a whole page misread, a
volume whose codes are offset, etc.).

## 16 December 2026: the nine editions added from the full scans

The same review was carried out for every hazardous-sector listing of the nine editions added on 16 December 2026 (1971, 1976, 1979,
1982, 1985, 1986, 1993, 1999, 2002): 13,606 listings, read against 991 page images in 112 chunks of at most 130 rows (a page never
split), each page shown as four overlapping tiles. The rows are appended after the 10,586 rows of the first review, which are
unchanged; the key is the same (volume, page, and the name and street as read before the review). Adjustments to the instructions:

- 1985 and 1986 print entries under town headings, but those listings are placed by their ZIP: city_fix is left empty there, and a
  wrong parsed ZIP is given with the printed town in the note (the file has no ZIP field).
- 1999 prints NAICS codes, some of 5 digits; they are recorded as printed (as in 2002), and the pipeline accepts 5- and 6-digit codes.
- Sixteen doubtful rows (matches inferred from codes or position, town questions, a possible home address) were decided again from
  the images by a second reviewer; the three disagreements replace the first reading.
- A blind re-check of 150 of these listings by reviewers who did not do the first pass is in
  data/results/scan_review_check_2026-12-16.csv.

## 21 December 2026: the printed ZIP of the 1985 and 1986 listings

The 1985 and 1986 editions are placed by their ZIP (geo_prep.city_for: the ZIP's town wins over the town heading), and the
OCR'd ZIP was often missing or wrong, so the review of 16 December left city_fix empty there. Every reviewed 1985 and 1986
listing that is a listing (3,069: 1,349 and 1,720) was read again on the page images for one thing: the ZIP printed on the
firm's own address line (the line with the street; with no street, the first address line under the name), never the ZIP of
the mailing or P O box line, of a parent firm's line or of another entry.

- Recorded in data/raw/dcm_scan_review_zip.csv: one row per row of dcm_scan_review.csv it extends, with that row's key (vol,
  page, name and street as parsed; under a shared key, the same order), and zip_printed, zip_status (printed / none /
  not_found) and a note. The rows of dcm_scan_review.csv are unchanged.
- consolidate.apply_scan_review applies it: printed sets the ZIP; none clears it (the listing is then placed by its street and
  town heading); not_found leaves the parsed ZIP. A row that extends no review row stops the run.
- Result: 3,066 printed (1985: 789 as parsed, 428 where the OCR gave none, 129 different; 1986: 1,396, 158, 166), 1 with no ZIP
  on its address line, 2 not found. The usual errors: a missing ZIP, one digit misread (80204 as 80206 or 80208, 80301 as
  80302), and the ZIP of another line (mailing line, a parent firm's out-of-state address).
- A blind re-check of 100 readings (50 per edition) by reviewers who did not do the first pass is in
  data/results/scan_review_zip_check_2026-12-21.csv.

## 22 December 2026: two transcribed pages and the listings the rebuild made hazardous

- **1986, printed pages 38 and 39.** The two-page scan p020.png had been cut 138 pixels to the right of its fold, through a column of
  text. The cut is corrected (pipeline/volumes.py), and because these OCR files predate it, the 53 listings of page 38 (three
  columns) and of the first column of page 39 were transcribed from the page image: data/raw/dcm_transcribed_pages.csv, which
  parse_all.py puts in place of the parsed text. Owners' and officers' names are not transcribed. The 9 review rows of the garbled
  listings were replaced by 22 rows (verdict ok) for the hazardous-sector listings of the transcription, in both review files.
- **402 listings that entered the hazardous sectors** when two coding errors were corrected: 329 of 1999 (the printed NAICS code had
  been replaced by a guess from the product line) and 73 of 1990 and 1992 (the code stood before a misread "(foreign)" or "(local)").
  They were read on 209 page images under the rules above, in seven chunks, and their rows are appended.
  Result: 258 ok, 143 fix, 1 not a listing; 30 print no hazardous-sector code of their own (it belonged to a neighbouring entry).
- A blind re-check of 50 of them by a reader who did not do the first pass agrees on the sector status, the printed codes, the street
  and the town of all 50 (data/results/scan_review_check_2026-12-22.csv).
- In the 1999 edition the parser sometimes runs two neighbouring entries together. The row is then decided for the firm named first;
  the second firm is named in the note and has no row of its own.
