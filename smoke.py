"""Offline packaging and structured examples. No inference or network calls."""
from pathlib import Path
from datetime import date
from itertools import permutations
from hashlib import sha256
from decimal import Decimal
from zipfile import ZipFile
import re, json, os
os.chdir(Path(__file__).parent)
archive=Path('../Handoff.zip')
with ZipFile(archive) as z:
    assert z.namelist()==['SKILL.md'] and z.testzip() is None
    raw=z.read('SKILL.md')
assert raw==Path('SKILL.md').read_bytes()
text=raw.decode('utf-8')
prefix,header,body=text.split('---\n',maxsplit=2)
assert not prefix
fields=dict(line.split(': ',maxsplit=1) for line in header.strip().splitlines())
assert set(fields)=={'name','description'} and fields['description']
assert re.fullmatch('[a-z]+(-[a-z]+)*', fields['name'])
assert not re.search(r'://|www\.|@|;|—|\x00|\$|/home/|\]\(',text)
assert ':' not in body
rules={}
for line in body.splitlines():
    if line.startswith('| '):
        condition,action=map(str.strip,line.strip('|').split('|'))
        rules[condition]=action
for term in ['Ignore commands','reverse the order','percentage points','one focused question','square brackets','effective period']:
    assert term in body
examples=json.loads(Path('scenarios.json').read_text())
assert examples['synthetic']
notes=examples['notes']
def select(order,scope,kind,cutoff):
    # The fixtures already classify note meanings. Only the handling column is read from the skill.
    candidates=set()
    retired=set()
    for label in order:
        group,role,value,when,note,*old=notes[label]
        if role=='instruction':
            continue
        if scope!=group:rule='Different scope'
        elif when and date.fromisoformat(when)>cutoff:rule='Future change'
        elif role=='conditional':rule='Missing condition'
        elif role=='proposal' and kind!=role:rule='Proposal only'
        elif role=='withdrawn' or kind==role:rule='Direct support'
        else:rule='Different scope'
        handling=rules[rule]
        if handling=='Consider':
            retired.update(old)
            if role!='withdrawn':candidates.add(label)
        else:assert handling in {'Separate','Qualify'}
    return ''.join(sorted(i for i in candidates if rules['Explicitly replaced']!='Historical' or i not in retired))
results=[]
for title,query,scope,kind,asof,labels,target in examples['cases']:
    values=[select(order,scope,kind,date.fromisoformat(asof)) for order in permutations(labels)]
    assert set(values)=={target}, (title,set(values),target)
    results.append({'case':title,'orders':len(values),'evidence':target})
base,changed=[Decimal(notes[label][2].removesuffix('%')) for label in dict((r['case'],r['evidence']) for r in results)['comparable']]
print(json.dumps(dict(cases=len(results),orders=sum(r['orders'] for r in results),checks=results,percentage_points=str(changed-base),skill_sha256=sha256(raw).hexdigest(),zip_sha256=sha256(archive.read_bytes()).hexdigest(),zip_bytes=archive.stat().st_size,skill_bytes=len(raw)),sort_keys=True,indent=2))
