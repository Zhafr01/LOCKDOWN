import json, os, sys
root=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(root,'game.json')
d=json.load(open(p))
errs=[]
# layout names
layouts={l['name'] for l in d['layouts']}
print('layouts:', sorted(layouts))
# resource names
res={r['name']:r['file'] for r in d['resources']['resources']}
missing=[(r['name'],r['file']) for r in d['resources']['resources'] if not os.path.exists(os.path.join(root,r['file']))]
print('resources total:', len(res), 'missing files:', len(missing))
for m in missing[:20]: print('  MISSING', m)
# per layout validate instances, vars, object refs
for L in d['layouts']:
    objnames={o['name'] for o in L['objects']}
    varnames={v['name'] for v in L.get('variables',[])}
    instnames=[i['name'] for i in L['instances']]
    for i in L['instances']:
        if i['name'] not in objnames:
            errs.append(f"{L['name']}: instance '{i['name']}' not in objects")
    # uuid uniqueness
    uuids=[i['persistentUuid'] for i in L['instances']]
    if len(set(uuids))!=len(uuids):
        errs.append(f"{L['name']}: duplicate persistentUuid")
    print(f"{L['name']}: objects={len(objnames)} instances={len(instnames)} vars={len(varnames)}")
# firstLayout
first = d.get('firstLayout') or d.get('properties', {}).get('firstLayout');
if first and first not in layouts:
    errs.append(f"firstLayout '{d['properties']['firstLayout']}' not a layout")
print('errors:', len(errs))
for e in errs: print('  ERR', e)
sys.exit(1 if errs else 0)
