"""parse_2002: town headings of the 2002 Geographical Section, and the four-column reading of its pages.

The 2002 pages print four columns. Read as three (until 16 Dec 2026) the parser joined neighbouring columns into one
line: two listings became one ("KROGER CO (311812) LASCO FITTINGS INC" at "3980 Quebec St Ste 151 80207-1633 4780 Holly
St#A"), and town headings shared a line with other text, so the listings that print no ZIP kept the previous town
(49 under Limon). Headings set on two lines, or with no "city"/"town"/"CDP", were missed even on a clean line."""
import parse_2002 as P
import parse_all


def _lines(*texts):
    return [dict(text=t, page=1, col=0) for t in texts]


def _heading(*texts):
    L = _lines(*texts)
    t = L[0]['text'].strip()
    m = P.HEADC.match(t)
    if m and 'Population' not in t:
        return m.group(1).strip().upper(), m.group(3).strip().upper(), 1
    h = P.heading_at(L, 0)
    return (h[0].strip().upper(), h[1], h[2]) if h else None


def test_single_line_heading():
    assert _heading('Limon town, Lincoln County', '2000 Population 2,071') == ('LIMON', 'LINCOLN', 1)


def test_heading_with_several_counties_on_two_lines():
    assert _heading('Littleton city, Arapahoe, Douglas, and', 'Jefferson County', '2000 Population 40,340') == ('LITTLETON', 'ARAPAHOE', 2)
    assert _heading('Longmont city, Boulder and Weld', 'County', '2000 Population 71,093') == ('LONGMONT', 'BOULDER', 2)
    assert _heading('Kremmling town,', 'Grand County', '2000 Population 1,578') == ('KREMMLING', 'GRAND', 2)


def test_place_and_type_on_separate_lines():
    assert _heading('Hotchkiss', 'town, Delta County', '2000 Population 968') == ('HOTCHKISS', 'DELTA', 2)


def test_heading_without_city_or_town():
    assert _heading('Loma, Mesa County', '2000 Population 350') == ('LOMA', 'MESA', 1)
    assert _heading('Livermore, Larimer County', '2000 Population 200') == ('LIVERMORE', 'LARIMER', 1)
    assert _heading('Gardner, Huerfano Cour', '2000 Population 200') == ('GARDNER', 'HUERFANO', 1)   # OCR of "County"
    assert _heading("‘Akron town, Washington County", '2000 Population 1,714') == ('AKRON', 'WASHINGTON', 1)


def test_text_that_is_not_a_heading():
    # an untyped place needs its "2000 Population" line; the page footer and listing lines are not headings
    assert _heading('Loma, Mesa County', 'ABC MACHINE (332710)') is None
    assert _heading('UNIVERSITY OF COLORADO, LEEDS SCHOOL', '2000 Population 600') is None
    assert _heading('PO Box 1019, 914 Second St Unit C', '2000 Population 60') is None
    assert _heading('KROGER CO (311812)', '3980 Quebec St Ste 151 80207-1633') is None


def test_pages_are_read_in_four_columns():
    import inspect
    assert 'parse_2002.parse(vol, year, 4)' in inspect.getsource(parse_all)
    assert inspect.signature(P.parse).parameters['ncols'].default == 4
