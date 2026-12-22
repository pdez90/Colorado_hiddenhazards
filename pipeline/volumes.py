"""Directory volumes used, their edition year and the parser for each format.
File names are those of the scans (spaces replaced by underscores). Duplicates excluded:
DCM_1968.pdf (= DCM_1968_part1), DCM_1968_SIC*.pdf, *_SIC*.pdf product sections where a geographic section exists,
DCM_2002_NAICS.pdf (code index only). 'DCM_1961 copy.pdf' is the 1984 edition (latest founding dates 1983-84).
The full scans of 1971, 1976, 1979, 1982, 1985, 1986, 1993, 1999 and 2002 received on 16 Dec 2026 replace the partial
scans of those editions (DCM_1985_part1/2, DCM_1986_part1/2, DCM_1993_part1, DCM_2002_part2 and the earlier single
files, kept in work/pdf/_superseded/). The DCM_1984.pdf of that delivery is the 1983-84 printing, already present as
DCM_1983_part1/2, and is not used."""
VOLUMES = {
  # volume:              (year, parser, ocr mode)
  'DCM_1961':            (1961, 'table', 'tsv'),
  'DCM_1962_part1_SIC':  (1962, 'table', 'tsv'),   # mislabelled: geographic section
  'DCM_1962_part2':      (1962, 'table', 'tsv'),
  'DCM_1965':            (1965, '1965',  'tsv'),
  'DCM_1966_part1':      (1966, 'block', 'tsv'),
  'DCM_1966_part2':      (1966, 'block', 'tsv'),
  'DCM_1967_part1':      (1967, 'block', 'tsv'),
  'DCM_1967_part2':      (1967, 'block', 'tsv'),
  'DCM_1968_part1':      (1968, 'block', 'tsv'),
  'DCM_1970_part1':      (1970, 'block', 'tsv'),
  'DCM_1970_part2':      (1970, 'block', 'tsv'),
  'DCM_1971':            (1971, 'block', 'tsv'),
  'DCM_1973_part1':      (1973, 'block', 'tsv'),
  'DCM_1973_part2':      (1973, 'block', 'tsv'),
  'DCM_1974_part1':      (1974, 'block', 'tsv'),
  'DCM_1974_part2':      (1974, 'block', 'tsv'),
  'DCM_1976':            (1976, 'block', 'tsv'),
  'DCM_1977_part1':      (1977, 'block', 'tsv'),
  'DCM_1977_part2':      (1977, 'block', 'tsv'),
  'DCM_1979':            (1979, 'block', 'tsv'),
  'DCM_1980_part1':      (1980, 'block', 'tsv'),
  'DCM_1980_part2':      (1980, 'block', 'tsv'),
  'DCM_1982':            (1982, 'block', 'tsv'),
  'DCM_1983_part1':      (1983, 'block', 'tsv'),
  'DCM_1983_part2':      (1983, 'block', 'tsv'),
  'DCM_1961_copy':       (1984, 'block', 'tsv'),
  'DCM_1985':            (1985, 'block', 'tsv'),   # full scan received 16 Dec 2026 (replaces DCM_1985_part1/2)
  'DCM_1986':            (1986, 'block', 'tsv'),   # full scan received 16 Dec 2026, two-page spreads (replaces DCM_1986_part1/2)
  'DCM_1988_part1':      (1988, '1988',  'tsv'),
  'DCM_1988_part2':      (1988, '1988',  'tsv'),
  'DCM_1988_part3':      (1988, '1988',  'tsv'),
  'DCM_1988_part4':      (1988, '1988',  'tsv'),
  'DCM_1990_part1':      (1990, 'para',  'tsv'),
  'DCM_1990_part2':      (1990, 'para',  'tsv'),
  'DCM_1990_part3':      (1990, 'para',  'tsv'),
  'DCM_1992_part1':      (1992, 'para',  'tsv'),
  'DCM_1992_part2':      (1992, 'para',  'tsv'),
  'DCM_1992_part3':      (1992, 'para',  'tsv'),
  'DCM_1993':            (1993, 'para',  'tsv'),   # full scan received 16 Dec 2026 (replaces DCM_1993_part1)
  'DCM_1999':            (1999, 'para',  'coltxt'),
  'DCM_2002':            (2002, '2002',  'tsv'),   # full scan received 16 Dec 2026, two-page spreads (replaces DCM_2002_part2)
}
# volumes scanned as two-page spreads (landscape images): pipeline/split_spreads.py cuts them at the fold into single
# printed pages before OCR, so that every parser sees one printed page per image; value = {original image: gutter x}
# for spreads whose fold the automatic search misses (checked by eye: the first 2002 spread holds the last, nearly empty
# page of the alphabetical section on the left, so the blank half-page and the gutter form one quiet band, 880-1385 px)
# (1986 p020.png: the automatic search found the gap inside the first column of the right-hand page, x=1463; the fold is at about 1325)
SPREAD_VOLUMES = {'DCM_1986': {'p020.png': 1325}, 'DCM_2002': {'p002.png': 1360}}
# what each edition prints: 1966 gives a product description but no SIC code (codes are inferred, never 'directory');
# only 1999 and 2002 print NAICS codes (in the SIC-era editions a 5-6 digit number is a house number or a ZIP)
NO_PRINTED_CODES = {1966}
NAICS_EDITIONS = {1999, 2002}
