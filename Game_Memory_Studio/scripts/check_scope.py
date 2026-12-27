#!/usr/bin/env python3
"""Design kit guard/P0 starter. Local check only, not sandbox/auth or production CI.
Usage: python check_scope.py --registry group-registry.json --routes ui-routes.json
       [--assignment ticket.json --changed changed-paths.json]
changed-paths.json = JSON array of all relevant repo-relative changed file paths,
including old/new rename paths and dirty/untracked. Trusted CI must generate it.
"""
import argparse, json, re, sys
from pathlib import Path, PurePosixPath

def norm(path, root=False):
    if not isinstance(path,str) or not path or '\\' in path or path.startswith('/') or ':' in path:
        raise ValueError(f'bad relative path: {path!r}')
    raw=path.rstrip('/')
    if any(x in ('','.','..') or x.endswith((' ','.')) for x in raw.split('/')):
        raise ValueError(f'bad path segment: {path!r}')
    if root != path.endswith('/'):
        raise ValueError(f'expected {"root/" if root else "file"}: {path!r}')
    return raw.casefold()+('/' if root else '')

def contains(root,path):
    return path.startswith(root)
def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))
def validate(reg, routes):
    groups={}; mods={}; work={}; paths=[]
    for g in reg['groups']:
        gid=g['groupId']
        if not re.fullmatch(r'G\d{2}',gid) or gid in groups: raise ValueError(f'duplicate/bad group {gid}')
        groups[gid]=g
        for m in g['modules']:
            if not re.fullmatch(r'M\d{2}',m) or m in mods: raise ValueError(f'duplicate/bad module {m}')
            mods[m]=gid
        for wo in g['workOrders']:
            if wo in work: raise ValueError(f'duplicate work order {wo}')
            work[wo]=gid
        for kind, root in [('ownedRoots',True),('ownedFiles',False)]:
            for p in g[kind]:
                n=norm(p,root)
                for prev,pr,pg in paths:
                    # exact same path, folder prefix, or file/folder same root
                    if n.rstrip('/')==prev.rstrip('/') or (pr and contains(prev,n)) or (root and contains(n,prev)):
                        raise ValueError(f'ownership overlaps {gid}:{p} and {pg}:{prev}')
                paths.append((n,root,gid))
    if set(mods)!=set(f'M{i:02}' for i in range(17)): raise ValueError('missing or extra module')
    seen=set(); orders=set()
    for r in routes['routes']:
        rid=r['routeId']; gid=r['groupId']; m=r['moduleId']
        if m not in mods or mods[m]!=gid or not rid.startswith('gms.'+m.lower()+'.') or rid.casefold() in seen:
            raise ValueError(f'bad/duplicate route {rid}')
        if r.get('visualOwner')!='G08' or r.get('serviceOwner')!=gid: raise ValueError(f'invalid visual/service owner {rid}')
        if r['order'] in orders: raise ValueError(f'duplicate route order {r["order"]}')
        seen.add(rid.casefold()); orders.add(r['order'])
    for gid,g in groups.items():
        expected={r['routeId'] for r in routes['routes'] if r['groupId']==gid}
        if set(g['routeIds'])!=expected or len(g['routeIds'])!=len(expected): raise ValueError(f'route ownership mismatch {gid}')
    return groups,work
def check(reg,routes,ticket,changed):
    groups,work=validate(reg,routes); gid=ticket['groupId']; wo=ticket['workOrderId']
    if gid not in groups or work.get(wo)!=gid or ticket.get('status')!='assigned':
        raise ValueError('ticket unassigned or work order not owned by group')
    if not re.fullmatch(r'[a-fA-F0-9]{40}|[a-fA-F0-9]{64}',ticket['baseCommit']): raise ValueError('invalid base commit')
    if not re.fullmatch(r'[a-fA-F0-9]{64}',ticket['contractHash']): raise ValueError('invalid contract hash')
    for key in ('ticketId','assignedBy','reviewer','leaseId'):
        if not isinstance(ticket.get(key),str) or not ticket[key].strip() or ticket[key].startswith('FILL'): raise ValueError(f'missing {key}')
    if not isinstance(changed,list): raise ValueError('changed paths must be array')
    if ticket.get('mode') not in ('write','review'): raise ValueError('invalid mode')
    if ticket['mode']=='review' and changed: raise ValueError('review-only cannot write')
    g=groups[gid]
    gr=[norm(x,True) for x in g['ownedRoots']]; gf={norm(x) for x in g['ownedFiles']}
    tr=[norm(x,True) for x in ticket['allowedRoots']]; tf={norm(x) for x in ticket['allowedFiles']}
    for root in tr:
        if not any(contains(x,root) for x in gr): raise ValueError(f'ticket root outside group: {root}')
    for f in tf:
        if f not in gf and not any(contains(x,f) for x in gr): raise ValueError(f'ticket file outside group: {f}')
    for path in changed:
        n=norm(path)
        if n not in tf and not any(contains(x,n) for x in tr): raise ValueError(f'changed path outside assignment: {path}')
    return len(changed)
def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--registry',required=True); a.add_argument('--routes',required=True)
    a.add_argument('--assignment'); a.add_argument('--changed')
    args=a.parse_args()
    try:
        reg=load(args.registry); routes=load(args.routes); groups,work=validate(reg,routes)
        print(f'VALID registry: {len(groups)} groups, {sum(len(g["modules"]) for g in groups.values())} modules, {len(routes["routes"])} routes')
        if bool(args.assignment)!=bool(args.changed): raise ValueError('provide assignment and changed together')
        if args.assignment: print(f'PASS path scope: {check(reg,routes,load(args.assignment),load(args.changed))} changed paths (not authorization or code review)')
        return 0
    except (ValueError,KeyError,TypeError,OSError,json.JSONDecodeError) as e:
        print(f'BLOCKED: {e}',file=sys.stderr); return 1
if __name__=='__main__': sys.exit(main())
