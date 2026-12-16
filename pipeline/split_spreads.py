"""Split the two-page spread images of the volumes in volumes.SPREAD_VOLUMES into single printed pages at the fold.
Run after extract.py and before ocr.py (run_all.sh does).

work/img/<vol>/pNNN.png (spreads, as extracted) are moved to work/img_spreads/<vol>/ and replaced by single pages,
numbered in reading order; portrait images (cover, inter-library-loan slip) are kept whole. The page map (new page ->
original image, half, cut position) is written to data/raw/spread_pages_<vol>.csv, so that a page number of these
volumes in the parsed records or the scan review can be traced to the scan. Rerunning is harmless: the pages are
cut again from work/img_spreads/<vol>/ and come out the same.

  python pipeline/split_spreads.py [volume ...]     # default: every volume in SPREAD_VOLUMES"""
import os, sys, glob, shutil, csv
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from volumes import SPREAD_VOLUMES

def find_gutter(a):
    """x of the fold of a two-page spread (grey array). The fold is the widest band without text near the middle:
    text has many black/white transitions down a pixel column, the white margins and the binding shadow have almost
    none (a column gap inside a page is narrow). The two printed text blocks are about equally wide, so the fold lies
    near the middle of the text extent."""
    h, w = a.shape
    b = (a[int(h * .08):int(h * .92)] < 140).astype(np.int8)
    tr = np.abs(np.diff(b, axis=0)).sum(0).astype(float); tr = np.convolve(tr, np.ones(5) / 5, 'same')
    quiet = tr <= max(2.0, tr.max() * .02)
    runs, i = [], 0
    while i < w:
        if quiet[i]:
            j = i
            while j < w and quiet[j]: j += 1
            runs.append((i, j)); i = j
        else: i += 1
    txt = np.where(tr > tr.max() * .2)[0]; mid = (txt[0] + txt[-1]) / 2
    near = [(-(j - i), (i + j) // 2) for i, j in runs if j - i >= 4 and abs((i + j) / 2 - mid) < w * .08]
    return int(min(near)[1]) if near else int(mid)

def split_volume(vol, overrides=None):
    overrides = overrides or {}
    src, od = f'work/img_spreads/{vol}', f'work/img/{vol}'
    if not os.path.isdir(src):
        if not os.path.isdir(od): print(vol, 'no page images (run extract.py first)'); return
        shutil.move(od, src)
    if os.path.isdir(od): shutil.rmtree(od)          # single pages of an earlier run: cut again from the spreads
    os.makedirs(od)
    rows, n = [], 0
    spreads = sorted(glob.glob(f'{src}/p*.png'))
    for f in spreads:
        im = Image.open(f); a = np.array(im.convert('L')); h, w = a.shape
        if w <= h:
            n += 1; im.save(f'{od}/p{n:03d}.png'); rows.append((n, os.path.basename(f), 'whole', '')); continue
        g = overrides.get(os.path.basename(f), find_gutter(a))
        for half, box in (('left', (0, 0, g, h)), ('right', (g, 0, w, h))):
            n += 1; im.crop(box).save(f'{od}/p{n:03d}.png'); rows.append((n, os.path.basename(f), half, g))
    os.makedirs('data/raw', exist_ok=True)
    with open(f'data/raw/spread_pages_{vol}.csv', 'w', newline='') as fh:
        wr = csv.writer(fh); wr.writerow(['page', 'original_image', 'half', 'gutter_x']); wr.writerows(rows)
    print(vol, 'images', len(spreads), '-> pages', n)

if __name__ == '__main__':
    for v in (sys.argv[1:] or SPREAD_VOLUMES):
        split_volume(v, SPREAD_VOLUMES.get(v, {}))
