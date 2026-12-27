#!/usr/bin/env python3
"""Static deliverable audit. This verifies design artifacts and guards, not Windows runtime."""
import json, re, subprocess, sys, tempfile, shutil, importlib.util
from pathlib import Path
import xml.etree.ElementTree as ET
P=Path(__file__).resolve().parent.parent
def get(name): return json.loads((P/name).read_text(encoding='utf-8'))
def check(v,m):
    if not v: raise AssertionError(m)
    print('PASS',m)
reg=get('governance/group-registry.json'); routes=get('governance/ui-routes.json'); ext=get('governance/ui-extensions.json'); plan=get('work-orders/plan.json')
spec=importlib.util.spec_from_file_location('guard',P/'scripts/check_scope.py'); guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
groups,work=guard.validate(reg,routes)
check(len(groups)==11 and sum(len(g['modules']) for g in groups.values())==17 and len(routes['routes'])==22,'11 unique groups / 17 modules / 22 routes, disjoint path ownership')
check(all(g['assignmentState']=='unassigned' for g in groups.values()),'No preassigned production tickets')
tasks={t['workOrderId']:t for t in plan['tickets']}
check(len(tasks)==len(plan['tickets'])==38 and set(tasks)==set(work),'38 unique work orders exactly match group registry')
check(all(t['groupId']==work[t['workOrderId']] and all(d in tasks for d in t['requiresAccepted']) for t in tasks.values()),'All task owners and dependencies valid')
visited=set();active=set()
def visit(w):
 if w in active:raise AssertionError('dependency cycle '+w)
 if w in visited:return
 active.add(w)
 for d in tasks[w]['requiresAccepted']:visit(d)
 active.remove(w);visited.add(w)
for w in tasks:visit(w)
check(len(visited)==38,'Dependency graph acyclic')
check(all((P/'agents'/f'{gid}.md').exists() and (P/'prompts'/f'{gid}.md').exists() for gid in groups),'11 group cards and 11 unique prompt files exist')
check(all('src/Gms.Presentation.' not in x and 'ui-starter/' not in x and 'src/Gms.App/' not in x for gid,g in groups.items() if gid not in ('G00','G08') for x in g['ownedRoots']),'No domain group owns UI roots')
check(all(r['visualOwner']=='G08' and r['serviceOwner']==r['groupId'] for r in routes['routes']),'All route visual ownership G08, service ownership preserved')
d=get('ui-starter/design/pages.json'); d2=get('ui-starter/src/Gms.UiPrototype/pages.json')
check(d==d2 and d['pageCount']==22 and set(x['routeId'] for x in d['pages'])==set(x['routeId'] for x in routes['routes']),'Main UI manifest copies/route IDs match')
ids=[x['tableId'] for x in d['pages']]+[v['controlId'] for x in d['pages'] for v in x['fields']+x['actions']]+[c['controlId'] for s in ext['surfaces'] for c in s['controls']]
check(len(ids)==175 and len(ids)==len(set(ids)),'175 unique reserved UI control IDs (158 main + 17 extension)')
check(all(x['visualOwner']=='G08' and all(len(r)==len(x['columns']) for r in x['rows']) for x in d['pages']) and ext['visualOwner']=='G08','Main/extension layouts G08; fixture table shape valid')
for f in P.rglob('*.json'):json.loads(f.read_text(encoding='utf-8'))
check(True,'All JSON documents parse')
try:
 import jsonschema
 for s,e in [('evidence.schema.json','evidence.example.json'),('ai-report.schema.json','ai-report.example.json')]:
  schema=get('contracts/'+s); ex=get('contracts/'+e);jsonschema.Draft202012Validator.check_schema(schema);jsonschema.Draft202012Validator(schema,format_checker=jsonschema.FormatChecker()).validate(ex)
 check(True,'Both JSON Schema sample documents validate')
except ImportError:print('NOT RUN JSON Schema validator package unavailable')
for f in list((P/'ui-starter/src/Gms.UiPrototype').glob('*.xaml'))+list((P/'ui-starter/src/Gms.UiPrototype').glob('*.csproj')):ET.parse(f)
check(True,'XAML and csproj XML syntax')
html=(P/'ui-starter/preview/Game_Memory_Studio_UI_Preview.html').read_text(encoding='utf-8')
scripts=re.findall(r'<script[^>]*>(.*?)</script>',html,re.S)
check(len(scripts)==2 and json.loads(scripts[0])==d,'Main HTML uses exact same JSON manifest')
quick=(P/'ui-starter/preview/Game_Memory_Studio_QuickInspect_v1.3.html').read_text(encoding='utf-8')
qscript=re.search(r'<script>(.*?)</script>',quick,re.S).group(1)
if shutil.which('node'):
 with tempfile.TemporaryDirectory() as tmp:
  for i,s in enumerate([scripts[1],qscript]):
   f=Path(tmp)/f'preview{i}.js';f.write_text(s);subprocess.run(['node','--check',str(f)],check=True)
 check(True,'Both browser preview scripts syntax-check')
else:print('NOT RUN node JS syntax check')
subprocess.run([sys.executable,str(P/'scripts/test_scope.py')],check=True)
print('NOT RUN actual Windows WPF build/render, native readers, ETW, OS HUD, live API, end-to-end production. Not production certification.')
