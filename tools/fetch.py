# Downloads the PokéAPI static files needed for the 151 first Pokémon into tools/cache/ (run from the repository root).
import json, os, sys, urllib.request, concurrent.futures as cf
BASE='https://raw.githubusercontent.com/PokeAPI/api-data/master/data/api/v2/'
def get(path):
    f='tools/cache/'+path.strip('/').replace('/','_')+'.json'
    if os.path.exists(f): return json.load(open(f))
    with urllib.request.urlopen(BASE+path.strip('/')+'/index.json',timeout=30) as r: d=json.load(r)
    json.dump(d,open(f,'w')); return d
ids=range(1,152)
with cf.ThreadPoolExecutor(16) as ex:
    P=list(ex.map(lambda i:get(f'pokemon/{i}'),ids))
    S=list(ex.map(lambda i:get(f'pokemon-species/{i}'),ids))
    abil=sorted({a['ability']['url'].rstrip('/').split('/')[-1] for p in P for a in p['abilities']},key=int)
    A=dict(zip(abil,ex.map(lambda i:get(f'ability/{i}'),abil)))
    types=sorted({t['type']['url'].rstrip('/').split('/')[-1] for p in P for t in p['types']},key=int)
    T=dict(zip(types,ex.map(lambda i:get(f'type/{i}'),types)))
print(len(P),len(S),len(A),len(T))
