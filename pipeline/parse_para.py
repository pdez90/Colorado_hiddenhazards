"""Paragraph formats.
1990-1993: NAME (caps line) / officers. street, City zip. (phone) County. Began in YYYY. N employees. Org. / SIC (scope) product.
1999:      NAME / phone / officers. street, City CO zip-4. County, Metro. Began YYYY. N people. Org. / NAICS:desc, scope.
2002:      city heading 'X city, Y County' / NAME (NAICS) / street zip / phone
"""
import re, sys, os, glob, json
sys.path.insert(0, os.path.dirname(__file__))
from segment import page_lines
from parse_block import fix_street, norm_digits, street_like
from geoctx import heading, CITIES
from rapidfuzz import fuzz, process
TOWNS=sorted(c for c in CITIES if len(c)>=4)
from volumes import NAICS_EDITIONS

def is_name(t):
    t=t.strip()
    if len(t)<3: return False
    if re.match(r"^\W{0,2}\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}",t) or 'FAX' in t.upper(): return False
    if sum(ch.isdigit() for ch in t)>len(t)*0.3: return False
    letters=re.sub(r"[^A-Za-z]","",t)
    if len(letters)<3: return False
    up=sum(c.isupper() for c in letters)/len(letters)
    if up<0.9: return False
    if re.match(r"^\d{3,4}\s*\(",t) or re.match(r"^\d{5,6}[:\-]",t): return False
    if re.search(r"\b(FAX|COUNTY|BEGAN)\b",t.upper()) and up<1: return False
    return True

ADDR = re.compile(r"(?:^|[\.;]\s+|,\s+(?=\d))((?:\d[\w\-/]*|PO Box|P O Box|One|Two|Three|Hwy|Highway|Rt|Route|County Rd|CR)\b[^\.]*?(?:\.[^\.\d][^\.]*?)??),\s*([A-Z][A-Za-z\.' ]+?)\s*(?:,?\s*CO)?\s*,?\s*([8&B][0O1][0-9OIlS]{3})(?:-\d{4})?\b")

ADDR2 = re.compile(r"(?<![\d\-])((?:\d{1,6}[A-Z]?|PO Box \d+)\s+[A-Za-z0-9][^,\.]{2,60}?(?:\.\s?[A-Z][^,\.]{0,30}?)?),\s*([A-Z][A-Za-z\.' ]+?)\s+(?:CO|C0|CQ|Co)\s*\.?\s*([8&B][0O1][0-9OIlS]{3})")
def parse_text_record(name, text, year, vol, page, col):
    r=dict(vol=vol,year=year,page=page,col=col,name=name.strip(),zip='',street='',city_ctx='',county_ctx='',sic=[],sic_desc=[],naics=[])
    t=re.sub(r"\s+"," ",text)
    t_nomail=re.sub(r"Mail(ing)?\s*:.*?(?=(\(\d{3}\)|[A-Z][a-z]+ County|Began|$))","",t)
    m=ADDR.search(t_nomail)
    if not m:
        m=ADDR2.search(t_nomail)
    raw_addr=''   # the street as printed (house number first), so the SIC scan can skip the house number
    if not m:
        m3=re.search(r"(?<![\d\-])(\d{1,6}[A-Z]?\s+[A-Za-z0-9][^,]{2,50}?)(?:,\s*(?:Ste|Suite|Unit|No|#)[^,]{0,12})?,\s*([8&B][0O1][0-9OIlS]{3})(?:-\d{4})?\b",t_nomail)
        if m3:
            raw_addr=m3.group(1)
            r['street']=fix_street(m3.group(1)); z=norm_digits(m3.group(2)); z='8'+z[1:]
            if z.isdigit(): r['zip']=z
            r['addr_raw']=m3.group(0)
    if m:
        raw_addr=m.group(1)
        r['street']=fix_street(m.group(1)); r['city_ctx']=re.sub(r"(\s+(CO|CC|C0|CQ))?\W*$","",m.group(2).strip().upper()).strip()
        z=norm_digits(m.group(3)); z='8'+z[1:]
        if z.isdigit(): r['zip']=z
        r['addr_raw']=m.group(0)
    mc=re.search(r"([A-Z][a-z]+(?: [A-Z][a-z]+)?) County",t)
    if mc: r['county_ctx']=mc.group(1).upper()
    mb=re.search(r"Beg[a-z]{1,3}\s*(?:in\s*)?(1[89]\d\d|20[0-2]\d)",t)
    if mb: r['est']=int(mb.group(1))
    ms=re.search(r"(\d[\d,]*\s*-\s*\d[\d,]*|\d[\d,]*\+?)\s*(employees|people|person)",t)
    if ms: r['size']=ms.group(1).replace(' ','')
    mo=re.search(r"(Private corporation|Public corporation|Sole proprietorship|Proprietorship|Partnership|Cooperative|Subsidiary|Division)",t)
    if mo: r['org']=mo.group(1)
    # the scope printed after the code ('3728 (foreign) aircraft ...') is often misread with a capital or a broken bracket ('Goreign)',
    # 'Gocal)', '{county)'); after a scope word the description may start with a capital or a digit (22 Dec 2026: such codes were lost)
    for c,d1,d2 in re.findall(r"(?<!Began )(?<!in )\b(\d{4})\s*(?:(?:\([a-z]+\)|[\(\{\[]?[A-Za-z]{3,10}[\)\}\]])\s*([A-Za-z0-9][^\.]{2,80})|([a-z][^\.]{2,80}))",t):
        d=d1 or d2
        # a 'mining' code 1000-1499 followed by street words is a house number ('1145 ithaca Dr, Boulder'), not an ore mill
        if 1000<=int(c)<=1499 and street_like(d): continue
        # the firm's own house number followed by a lower-case street ('3000 ist Ave' = 3000 1st Ave) or the employee count
        # ('2000 employees') is not a code: SIC 3000 would have made the firm a rubber & plastics maker
        if raw_addr.lower().startswith((c+' '+d.strip()[:3]).lower()) or re.match(r"(?i)(?:employees|people|persons?)\b",d.strip()): continue
        if (2000<=int(c)<=3999 or 1000<=int(c)<=1499) and c not in r['sic']: r['sic'].append(c); r['sic_desc'].append(d.strip())
    # NAICS codes exist only in the 1999 and 2002 editions; before that 'ddddd-' is a house number or ZIP ('11705 Teller St')
    for c,d in (re.findall(r"\b(\d{5,6})\s?[:\-]\s?([A-Za-z][^,\.]{2,70})",t) if year in NAICS_EDITIONS else []):
        if c[:2] in ('31','32','33','21','11','42','54','56','81','22'): r['naics'].append(c); r['sic_desc'].append(d.strip())
    return r

def settle_city(addr_city, head_city, recent):
    """Town of one listing. addr_city: the town read in its address ('' when the address was not parsed); head_city: the
    town heading in force; recent: towns read in the addresses of the preceding listings under this heading (newest last).
    * an address town that is not a known place but reads like the heading's ('BOUKIER', 'BOUICIER' under BOULDER) is the
      heading's town;
    * a listing without an address town takes the heading's town, unless the three preceding listings with an address
      all name one other known town: then the heading is stale (the OCR dropped the BOULDER heading of 1992 and 104
      Boulder firms were filed under BLACK HAWK, the heading before it) and their town is used."""
    a=(addr_city or '').upper().strip(); h=(head_city or '').upper().strip()
    if a:
        if a in CITIES: return a
        if h and fuzz.ratio(a,h)>=65: return h
        last=[c for c in recent if c in CITIES][-1:]
        if last and fuzz.ratio(a,last[0])>=65: return last[0]
        return a
    known=[c for c in recent if c in CITIES]
    if len(known)>=3 and known[-1]==known[-2]==known[-3] and known[-1]!=h: return known[-1]
    return h

def parse_lines(L, vol, year, geographic=True):
    """geographic: the listings stand under town headings (1990-1993); the 1999 volume is not arranged by town."""
    recs=[]; cur=None; city=''; hseq=0
    for l in L:
        t=l['text'].strip()
        if not t or re.match(r"^\d{1,3}$",t) or re.search(r"GEOGRAPHICAL SECTION",t.upper()): continue
        # 'Aurora, Cont' as before; in capitals only when the line ends there ('BOULDER, CONT.' but not 'ADOLPH COORS CO, CONTAINER MFG')
        mcont=re.match(r"^([A-Z][A-Z \.']+),\s*Cont",t) or (re.match(r"^([A-Z][A-Z \.']+),\s*CONT(?:INUED|'D)?\W*$",t) if geographic and len(t)<40 else None)
        if mcont:
            # running title 'BOULDER, CONT.': the town of the page's first listings. A title the OCR garbled ('UTTLETON, CONT.')
            # is the current town if it reads like it, a known town if it reads like exactly one, else it changes nothing
            c=mcont.group(1).strip().upper()
            if c in CITIES or not geographic: city=c; hseq+=1
            elif city and fuzz.ratio(c,city)>=65: pass
            else:
                m2=process.extract(c,TOWNS,scorer=fuzz.ratio,limit=2)
                if m2 and m2[0][1]>=80 and (len(m2)<2 or m2[0][1]>m2[1][1]): city=m2[0][0]; hseq+=1
            continue
        if re.match(r"^\(\s*[A-Z][a-z]+(?: [A-Z][a-z]+)? County\s*\)$",t): continue
        hh=heading(t) if t.isupper() and len(t)<30 else None
        if hh and hh[0] in ('city','both'):
            city=hh[1]; hseq+=1
            if cur: recs.append(cur); cur=None
            continue
        if is_name(t) and not (cur and cur['text'].rstrip().endswith((',','-')) and len(cur['text'])<40) and not (cur and cur['text']=='' and len(cur['name'])<45 and not re.search(r"(INC|CO|CORP|LTD|LLC|COMPANY)\.?$",cur['name'])):
            if cur: recs.append(cur)
            cur=dict(name=t,text='',page=l.get('page',0),col=l.get('col',0),city=city,hseq=hseq)
        elif cur: cur['text']+=' '+t
    if cur: recs.append(cur)
    out=[]; recent=[]; seq=None
    for c in recs:
        r=parse_text_record(c['name'],c['text'],year,vol,c['page'],c['col'])
        if c['hseq']!=seq: recent=[]; seq=c['hseq']
        town=settle_city(r['city_ctx'],c.get('city'),recent) if geographic else (r['city_ctx'] or c.get('city') or '')
        if r['city_ctx']: recent.append(town)
        r['city_ctx']=town
        if r['zip'] or r['sic'] or r['naics'] or r.get('est'): out.append(r)
    return out

def parse_tsv(vol,tsvdir,year,ncols=3):
    L=[]
    for p in sorted(glob.glob(f"{tsvdir}/{vol}/p*.tsv")):
        pg=int(os.path.basename(p)[1:4])
        pl,_=page_lines(p,ncols=ncols)
        for l in pl: l['page']=pg; L.append(l)
    return parse_lines(L,vol,year)

def parse_coltxt(vol,year):
    L=[]
    for p in sorted(glob.glob(f"work/coltxt/{vol}/p*.txt")):
        pg=int(os.path.basename(p)[1:4]); col=0
        for line in open(p):
            if line.startswith('=====COL'): col=int(line.split()[-1]); continue
            L.append(dict(text=line.rstrip('\n'),page=pg,col=col))
    return parse_lines(L,vol,year,geographic=False)

if __name__=='__main__':
    vol=sys.argv[1]; year=int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else 'tsv'
    R=parse_coltxt(vol,year) if mode=='coltxt' else parse_tsv(vol,'work/tsv',year)
    with open(f'work/parsed/{vol}.jsonl','w') as f:
        for r in R: f.write(json.dumps(r)+'\n')
    print(vol,len(R),'zip',sum(1 for r in R if r['zip']),'sic',sum(1 for r in R if r['sic']),'naics',sum(1 for r in R if r['naics']),'est',sum(1 for r in R if r.get('est')))
