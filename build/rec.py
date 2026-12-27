"""Record helpers for numbered analyses.

English text lives in the section modules; the Arabic block for each section is
appended to the same module as a dict keyed by the English title, so both
languages share one set of computed variables.
"""

SECTIONS = [
    ('A', 'الدوري الإنجليزي 1888–2022', 'English league football 1888–2022', 'english_football'),
    ('B', 'الدوري الإيطالي (سيري آ) 1929–2022', 'Italian Serie A 1929–2022', 'italian_football'),
    ('C', 'تنس الرجال ATP 2019', 'Men’s tennis ATP 2019', 'atp_matches_2019'),
    ('D', 'تنس السيدات WTA 2019', 'Women’s tennis WTA 2019', 'wta_matches_2019'),
    ('E', 'الغولف PGA موسم 2022', 'PGA Tour 2022 season', 'pga_results'),
    ('F', 'البيسبول MLB 2019 و2024', 'MLB team seasons 2019 and 2024', 'mlb_teams'),
    ('G', 'غولدن ستايت ووريورز 2016 و2019', 'Golden State Warriors 2016 and 2019', 'warriors'),
    ('H', 'جودة المصدر والتغطية', 'Source quality and coverage', 'all'),
]

RECORDS = []
AR_BLOCKS = {}

def A(sec, ds, value, en, ar=None, num=None):
    """en = (title, detail, formula, assumption, conclusion, analogy, why)."""
    assert len(en) == 7, en
    RECORDS.append({'sec': sec, 'ds': ds, 'value': value, 'num': num,
                    'en': dict(zip(('t', 'd', 'f', 'a', 'c', 'm', 'w'), en)),
                    'ar': None if ar is None else dict(zip(('t', 'd', 'f', 'a', 'c', 'm', 'w'), ar))})

def register_ar(sec, block):
    AR_BLOCKS[sec] = block

def finalize():
    for i, r in enumerate(RECORDS, 1):
        r['id'] = 'an-%03d' % i
        r['n'] = i
        if r['ar'] is None:
            block = AR_BLOCKS.get(r['sec'])
            assert block is not None, ('no Arabic block for section', r['sec'])
            title = r['en']['t']
            assert title in block, ('missing Arabic for', r['sec'], title)
            vals = block[title]
            assert len(vals) == 7, (title, len(vals))
            r['ar'] = dict(zip(('t', 'd', 'f', 'a', 'c', 'm', 'w'), vals))
    return RECORDS
