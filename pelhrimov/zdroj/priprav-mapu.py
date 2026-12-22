# Jen při předělávání mapy: odpověď Overpass API na osm-dotaz.txt ulož sem jako d.json, spusť tady a data.json přejmenuj na mapa.json.
import json,math
d=json.load(open('d.json'))['elements'];la0,lo0=49.4312,15.2233;R=345
def P(g):return(round((g['lon']-lo0)*111320*math.cos(math.radians(la0)),1),round((la0-g['lat'])*110950,1))
def area(p):return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
def inside(p,x,z):
    c=False;j=len(p)-1
    for i in range(len(p)):
        if(p[i][1]>z)!=(p[j][1]>z) and x<(p[j][0]-p[i][0])*(z-p[i][1])/(p[j][1]-p[i][1])+p[i][0]:c=not c
        j=i
    return c
B=[];names={}
for e in d:
    t=e.get('tags',{})
    if 'building' not in t:continue
    if e['type']=='relation':
        o=[m for m in e['members'] if m['role']=='outer' and m.get('geometry')]
        if len(o)!=1:print('rel skip',e['id'],len(o));continue
        g=o[0]['geometry']
    else:g=e['geometry']
    p=[P(q) for q in g]
    if p[0]==p[-1]:p=p[:-1]
    q=[]
    for v in p:
        if not q or math.dist(q[-1],v)>.35:q.append(v)
    p=q
    if len(p)<3:continue
    a=area(p)
    if a<0:p=p[::-1];a=-a
    cx=sum(v[0] for v in p)/len(p);cz=sum(v[1] for v in p)/len(p)
    if math.hypot(cx,cz)>R:continue
    k=t['building'];n=t.get('name','')
    if k in('garage','garages','service','industrial') or t.get('height')=='32' or n in('Obchodní centrum','voliéry') or 'odpad' in n or a<14:continue
    if a>1150 and k in('warehouse','commercial','retail','yes','supermarket'):print('big drop',e['id'],k,round(a),round(cx),round(cz),n);continue
    B.append({'p':p,'k':k,'n':n,'a':a,'id':e['id'],'c':(cx,cz)})
W={'primary':8,'secondary':8,'secondary_link':5,'primary_link':5,'tertiary':7,'residential':6,'living_street':5.5,'pedestrian':6,'service':3.4,'footway':1.8,'path':1.5,'steps':2,'cycleway':2}
N={};nodes=[];ways=[]
for e in d:
    t=e.get('tags',{});h=t.get('highway')
    if h not in W or t.get('area')=='yes' or e['type']!='way':continue
    seq=[]
    for nid,g in zip(e['nodes'],e['geometry']):
        x,z=P(g)
        if math.hypot(x,z)>R:
            if len(seq)>1:ways.append((h,t.get('name',''),seq))
            seq=[];continue
        if nid not in N:N[nid]=len(nodes);nodes.append((x,z))
        seq.append(N[nid])
    if len(seq)>1:ways.append((h,t.get('name',''),seq))
main=('primary','secondary','secondary_link','tertiary','residential','living_street','pedestrian')
print(len(B),'budov',len(nodes),'uzlu',len(ways),'cest')
hit={}
for h,n,s in ways:
    if h not in main:continue
    for a,b in zip(s,s[1:]):
        A,C=nodes[a],nodes[b];L=math.dist(A,C);m=max(1,int(L/1))
        for i in range(m+1):
            x=A[0]+(C[0]-A[0])*i/m;z=A[1]+(C[1]-A[1])*i/m
            for q in B:
                if abs(q['c'][0]-x)<60 and abs(q['c'][1]-z)<60 and inside(q['p'],x,z):hit.setdefault((q['id'],q['k'],q['n']),[]).append((round(x),round(z),n))
for k,v in hit.items():print(k,len(v),v[0],v[-1])
for q in B:
    if q['n'] and q['n'] in('Horní brána','Dolní brána','svatý Bartoloměj','zámek Pelhřimov','Šrejnarovský dům','svatý Vít','svatý Kříž'):print(q['n'],round(q['a']),q['p'])
for e in d:
    t=e.get('tags',{})
    if e['type']!='way' or not e.get('geometry'):continue
    if t.get('highway')=='pedestrian' and t.get('area')=='yes':print('area',[P(g) for g in e['geometry']][:12])
    if t.get('amenity')=='fountain':print('fountain',P(e['geometry'][0]))
green=[[P(g) for g in e['geometry']] for e in d if e['type']=='way' and e.get('geometry') and(e['tags'].get('leisure')=='park' or e['tags'].get('landuse') in('grass','village_green') or e['tags'].get('natural') in('scrub','grassland'))]
green=[[v for v in g] for g in green if min(math.hypot(*v) for v in g)<R]
water=[[P(g) for g in e['geometry'] if math.hypot(*P(g))<R+60] for e in d if e['type']=='way' and e.get('geometry') and 'waterway' in e['tags']]
trees=[P(e) for e in d if e['type']=='node' and e.get('tags',{}).get('natural')=='tree' and math.hypot(*P(e))<R]
wall=[[P(g) for g in e['geometry']] for e in d if e['type']=='way' and e.get('geometry') and e['tags'].get('barrier')=='city_wall']
flat=lambda p:[c for v in p for c in v]
json.dump({'b':[[flat(q['p']),q['k'],q['n']] for q in B],'n':flat(nodes),'w':[[h,n,s] for h,n,s in ways],'g':[flat(g) for g in green],'v':[flat(w) for w in water if len(w)>1],'t':flat(trees),'z':[flat(w) for w in wall]},open('data.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(os.path.getsize('data.json'),len(green),len(water),len(trees),len(wall))
