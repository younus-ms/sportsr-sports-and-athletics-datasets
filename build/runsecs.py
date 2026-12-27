import sec_a, sec_b, sec_c, sec_d, sec_e, sec_f, sec_g, sec_h
import rec, json
rs = rec.finalize()
print('analyses:', len(rs))
from collections import Counter
print(Counter(r['sec'] for r in rs))
for r in rs[:3] + rs[-3:]:
    print(r['n'], r['sec'], r['value'], '|', r['en']['t'][:60])
json.dump(rs, open('records.json','w'), ensure_ascii=False, indent=1)
