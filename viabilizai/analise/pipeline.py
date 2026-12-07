"""Gera e valida uma matriz de cenários sintéticos; não usa dados de pessoas."""
from itertools import product
from pathlib import Path
import csv, json
from collections import Counter
ROOT = Path(__file__).resolve().parent
DOMAINS = {'goal': ['study','job','move'], 'budget':['low','mid','high'], 'location':['local','away','unknown'], 'support':['low','mid','high']}
raw = [dict(zip(DOMAINS, values)) for values in product(*DOMAINS.values())]
clean = [{k: str(row[k]).strip().lower() for k in DOMAINS} for row in raw]
assert all(all(r[k] in DOMAINS[k] for k in DOMAINS) for r in clean)
assert len({tuple(r.values()) for r in clean}) == len(clean) == 81
for r in clean:
    r['financial_barrier'] = int(r['budget']=='low')
    r['geographic_barrier'] = int(r['location']=='away')
    r['support_gap'] = int(r['support'] in ('low','mid'))
    r['recommendations'] = 3 + int(r['location'] != 'local')
with (ROOT/'cenarios.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(clean[0])); w.writeheader(); w.writerows(clean)
summary={'n':len(clean),'missing':sum(v=='' for r in clean for v in r.values()),'duplicates':len(clean)-len({tuple(r[k] for k in DOMAINS) for r in clean}), 'frequencies': {k:dict(Counter(r[k] for r in clean)) for k in DOMAINS}, 'financial':sum(r['financial_barrier'] for r in clean),'geographic':sum(r['geographic_barrier'] for r in clean),'support':sum(r['support_gap'] for r in clean),'recommendations':dict(Counter(r['recommendations'] for r in clean)),'mean_recommendations':sum(r['recommendations'] for r in clean)/len(clean)}
(ROOT/'resumo.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
