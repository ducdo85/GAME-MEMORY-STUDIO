#!/usr/bin/env python3
"""Offline smoke tests for guard starter. No actual repo or provider is accessed."""
import json,copy
from pathlib import Path
from check_scope import validate,check
p=Path(__file__).resolve().parent.parent
r=json.loads((p/'governance/group-registry.json').read_text(encoding='utf-8'))
u=json.loads((p/'governance/ui-routes.json').read_text(encoding='utf-8'))
validate(r,u)
t=dict(ticketId='test-only',groupId='G02',workOrderId='WO-040-A',assignedBy='fixture-coordinator',reviewer='fixture-reviewer',status='assigned',mode='write',baseCommit='0'*40,contractHash='0'*64,branch='feature/G02/WO-040-A',allowedRoots=['src/Gms.Features.Scanner/'],allowedFiles=[],leaseId='fixture-lease')
assert check(r,u,t,['src/Gms.Features.Scanner/ScanEngine.cs'])==1
cases=[
(r,u,t,['src/Gms.Contracts/ReadRequest.cs']),
(r,u,t,['src/Gms.Features.ScannerOther/Bad.cs']),
(r,u,t,['src/Gms.Features.Scanner/../Gms.Contracts/Bad.cs']),
(r,u,t,['src/Gms.Presentation.Pages/M04/ScanPage.xaml']),
(r,u,dict(t,mode='review'),['src/Gms.Features.Scanner/ScanEngine.cs']),
(r,u,dict(t,workOrderId='WO-080'),[])]
r2=copy.deepcopy(r);r2['groups'][1]['modules'].append('M04'); cases.append((r2,u,t,[]))
u2=copy.deepcopy(u);u2['routes'][1]['routeId']=u2['routes'][0]['routeId'];cases.append((r,u2,t,[]))
for a,b,c,d in cases:
    try: check(a,b,c,d); raise AssertionError('unexpected pass')
    except ValueError: pass
print('PASS: 1 permitted case; 8 rejected cases. No real Git or provider tested.')
