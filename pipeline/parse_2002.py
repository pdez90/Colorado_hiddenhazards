import re, sys, os, glob, json
sys.path.insert(0, os.path.dirname(__file__))
from segment import page_lines
from parse_block import fix_street, norm_digits
HEADC = re.compile(r"^([A-Z][A-Za-z\.' ]+?)\s+(city|town|CDP|City and County)?\s*,\s*([A-Z][A-Za-z ]+?)\s+County", re.I)
# Town headings that HEADC misses (16 Dec 2026): a heading set on two lines ("Littleton city, Arapahoe, Douglas, and" /
# "Jefferson County"; "Hotchkiss" / "town, Delta County"), a place without "city"/"town"/"CDP" ("Loma, Mesa County"),
# and OCR noise before or in the word County ("'Akron town, ...", "Gardner, Huerfano Cour", "Lewis, Montezuma Couty").
# Each heading is followed by its "2000 Population" line, which confirms the forms HEADC does not accept.
NOISE = "\u2018\u2019'\"`.,:; "
PLACE = r"[A-Z][A-Za-z\.']*(?:[ -]+(?:[A-Z][A-Za-z\.']*|of))*"
TYPE = r"(?:city|town|CDP|City and County)"
CTY_END = re.compile(r"^(?:(?:and\s+)?((?:[A-Z][A-Za-z\.']*\s*,?\s*(?:and\s+)?)+?)\s+)?Co[a-z]{1,4}t?y?$")   # "County", "Cour", "Couty", "Jefferson County"
TYPED = re.compile(rf"^({PLACE})\s+({TYPE})\s*,\s*(.*)$")
UNTYPED = re.compile(rf"^({PLACE})\s*,\s*((?:[A-Z][A-Za-z\.']*\s*,?\s*(?:and\s+)?)+?)(?:\s+Co[a-z]{{1,4}}t?y?)?$")
TYPE_LINE = re.compile(rf"^({TYPE})\s*,\s*(.*)$")
def _counties(txt):
    txt = re.sub(r"\bCo[a-z]{1,4}t?y?$", "", txt or "").strip(" ,")
    parts = [p.strip() for p in re.split(r",|\band\b", txt) if p.strip()]
    return parts[0].upper() if parts else ""
def heading_at(L, i):
    """(city, county, lines used) when line i opens a town heading of one of the forms HEADC misses, else None."""
    t = L[i]['text'].strip().lstrip(NOISE).strip()
    nxt = L[i + 1]['text'].strip() if i + 1 < len(L) else ''
    def pop_within(k):   # the "2000 Population" line within two lines after line i+k-1
        return any('Popul' in L[j]['text'] for j in range(i + k, min(len(L), i + k + 2)))
    m = TYPED.match(t)
    if m:
        rest = m.group(3).strip()
        if CTY_END.match(nxt) and not re.search(r"Co[a-z]{1,4}t?y?$", rest):
            return m.group(1), _counties(rest + ' ' + nxt), 2
        return (m.group(1), _counties(rest), 1) if pop_within(1) else None
    m2 = TYPE_LINE.match(nxt)
    if re.fullmatch(PLACE, t) and m2 and pop_within(2):
        return t, _counties(m2.group(2)), 2
    m = UNTYPED.match(t)
    if m and re.search('[a-z]', m.group(1)) and pop_within(1):   # the page footer "UNIVERSITY OF COLORADO, LEEDS SCHOOL ..." is in capitals
        return m.group(1), _counties(m.group(2)), 1
    return None
NAMEL = re.compile(r"^(.*?[A-Z0-9&].*?)\s*\(\s*([0-9OIlS]{5,6})\s*\)\s*$")
def parse(vol, year, ncols=4):
    L=[]
    for p in sorted(glob.glob(f"work/tsv/{vol}/p*.tsv")):
        pg=int(os.path.basename(p)[1:4])
        pl,_=page_lines(p,ncols=ncols)
        for l in pl: l['page']=pg; L.append(l)
    recs=[]; city=''; county=''; pend=None
    i=0
    while i<len(L):
        t=L[i]['text'].strip()
        m=HEADC.match(t)
        if m and 'Population' not in t:
            city=m.group(1).strip().upper(); county=m.group(3).strip().upper(); i+=1; continue
        h=heading_at(L,i)
        if h:
            city=h[0].strip().upper(); county=h[1]; i+=h[2]; continue
        mn=NAMEL.match(t)
        if not mn and i+1<len(L) and re.match(r"^\(\s*[0-9OIlS]{5,6}\s*\)\s*$",L[i+1]['text'].strip()):
            mn=NAMEL.match(t+' '+L[i+1]['text'].strip()); i+=1 if mn else 0
        if mn:
            name=mn.group(1).strip(); naics=norm_digits(mn.group(2))
            street=''; z=''
            if i+1<len(L):
                a=L[i+1]['text'].strip()
                mz=re.search(r"\b([8B&][0O1][0-9OIlS]{3})(?:-?\d{4})?\s*$",a)
                if mz:
                    zz=norm_digits(mz.group(1)); zz='8'+zz[1:]
                    if zz.isdigit(): z=zz
                    street=fix_street(a[:mz.start()])
                    i+=1
            recs.append(dict(vol=vol,year=year,page=L[i]['page'],col=L[i]['col'],name=name,street=street,zip=z,city_ctx=city,county_ctx=county,
                             sic=[],sic_desc=[],naics=[naics] if naics.isdigit() else []))
        i+=1
    return recs
if __name__=='__main__':
    vol=sys.argv[1]; year=int(sys.argv[2]); nc=int(sys.argv[3]) if len(sys.argv)>3 else 2
    R=parse(vol,year,nc)
    with open(f'work/parsed/{vol}.jsonl','w') as f:
        for r in R: f.write(json.dumps(r)+'\n')
    print(vol,len(R),'zip',sum(1 for r in R if r['zip']),'naics',sum(1 for r in R if r['naics']),'city',sum(1 for r in R if r['city_ctx']))
