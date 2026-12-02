"""Builds pokemons.json, types.json and abilities.json from the PokéAPI static data.

Run tools/fetch.py first (it fills tools/cache/), then this script from the repository root:
    python3 tools/fetch.py && python3 tools/build.py
The structure stays close to the PokéAPI on purpose: learners transform it themselves.
"""
import glob
import json

L = lambda d: d['language']['name']
KEEP = ('fr', 'en')
P = [json.load(open(f'tools/cache/pokemon_{i}.json')) for i in range(1, 152)]
S = [json.load(open(f'tools/cache/pokemon-species_{i}.json')) for i in range(1, 152)]
A = {d['name']: d for d in (json.load(open(f)) for f in glob.glob('tools/cache/ability_*.json'))}
T = {d['name']: d for d in (json.load(open(f)) for f in glob.glob('tools/cache/type_*.json'))}

pokemons = []
for p, s in zip(P, S):
    pokemons.append({
        'id': p['id'], 'name': p['name'],
        'names': [{'language': L(n), 'name': n['name']} for n in s['names'] if L(n) in ('fr', 'en', 'ja')],
        'height': p['height'], 'weight': p['weight'],
        'types': [{'slot': t['slot'], 'type': t['type']['name']} for t in p['types']],
        'stats': [{'base_stat': x['base_stat'], 'stat': x['stat']['name']} for x in p['stats']],
        'abilities': [{'ability': a['ability']['name'], 'is_hidden': a['is_hidden']} for a in p['abilities']],
        'flavor_text_entries': [{'flavor_text': f['flavor_text'], 'language': L(f), 'version': f['version']['name']}
                                for f in s['flavor_text_entries'] if L(f) in KEEP],
        'sprites': {'front_default': p['sprites']['front_default'],
                    'other': {'official-artwork': {'front_default': p['sprites']['other']['official-artwork']['front_default']}}},
    })

def named(items):
    return [{'name': k, 'names': {L(n): n['name'] for n in v['names'] if L(n) in KEEP}}
            for k, v in sorted(items.items(), key=lambda kv: kv[1]['id'])]

for name, data in (('pokemons', pokemons), ('types', named(T)), ('abilities', named(A))):
    json.dump(data, open(f'{name}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
