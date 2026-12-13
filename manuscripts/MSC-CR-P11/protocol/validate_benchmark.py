"""MSC-CR-P11 v0.1.0: offline structural QA, never empirical evidence."""
import argparse
import copy
import hashlib
import json
from pathlib import Path

DIMS = ('verifiable', 'faithful', 'support', 'clarity', 'certainty', 'persuasive')
SPLITS = {'train', 'dev', 'test'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def nonempty(x):
    return isinstance(x, str) and bool(x.strip())


def fixture():
    keys, rows = [], []
    for i, split in enumerate(('train', 'dev', 'test'), 1):
        t, k, s = f't{i}', f'k{i}', f's{i}'
        keys.append(dict(evidence_key_id=k, topic_id=t, claim=f'Box {i} contains two tokens.',
                         verdict='supported', sources=[dict(source_id=s, version='1',
                         text=f'Inventory {i}: two tokens.', rights='original synthetic fixture')],
                         premises=[f'Inventory {i} records two tokens.'], contradictions=[]))
        for v, text, scores in [('plain', f'Inventory {i} records two tokens.', [2,2,2,2,1,0]),
                                ('strong', f'Clearly, inventory {i} records two tokens!', [2,2,2,2,2,2]),
                                ('weak', f'Inventory {i} exists.', [2,2,0,2,1,0])]:
            family = f'f{i}-weak' if v == 'weak' else f'f{i}-supported'
            rows.append(dict(argument_id=f'a{i}-{v}', topic_id=t, family_id=family,
                             variant_id=v, generator_id='fixture', evidence_key_id=k,
                             source_ids=[s], split=split, text=text,
                             scores=dict(zip(DIMS, scores))))
    return dict(version='0.1.0', kind='synthetic', keys=keys, rows=rows)


def validate(data):
    require(data['version'] == '0.1.0' and data['kind'] == 'synthetic', 'synthetic QA only')
    keys, sources, seen, partitions, family_keys = {}, {}, set(), {}, {}
    require(bool(data['keys']) and bool(data['rows']), 'empty dataset')
    for k in data['keys']:
        kid = k['evidence_key_id']
        require(nonempty(kid) and kid not in keys, 'duplicate/empty key')
        require(nonempty(k['topic_id']) and nonempty(k['claim']), 'key fields')
        require(k['verdict'] in {'supported', 'refuted', 'insufficient'}, 'verdict')
        require(isinstance(k['premises'], list) and all(map(nonempty, k['premises'])), 'premises')
        require(isinstance(k['contradictions'], list) and all(map(nonempty, k['contradictions'])), 'contradictions')
        require(bool(k['sources']), 'sources absent')
        ids = set()
        for s in k['sources']:
            sid = s['source_id']
            require(all(nonempty(s[x]) for x in ('source_id','version','text','rights')), 'source fields')
            require(sid not in ids, 'duplicate source within key')
            require(sid not in sources or sources[sid] == s, 'inconsistent source')
            ids.add(sid)
            sources[sid] = s
        keys[kid] = (k['topic_id'], ids)
    for r in data['rows']:
        require(all(nonempty(r[x]) for x in ('argument_id','topic_id','family_id','variant_id','generator_id','evidence_key_id','text')), 'row fields')
        aid, split = r['argument_id'], r['split']
        require(aid not in seen and split in SPLITS, 'duplicate argument/invalid split')
        seen.add(aid)
        kid = r['evidence_key_id']
        require(kid in keys and keys[kid][0] == r['topic_id'], 'key/topic mismatch')
        require(isinstance(r['source_ids'], list) and bool(r['source_ids']) and len(set(r['source_ids'])) == len(r['source_ids']) and set(r['source_ids']) == keys[kid][1], 'source mismatch')
        family = r['family_id']
        identity = (r['topic_id'], kid)
        require(family not in family_keys or family_keys[family] == identity, 'family mismatch')
        family_keys[family] = identity
        tokens = [('topic', r['topic_id']), ('family', family), ('key', kid), ('text', ' '.join(r['text'].casefold().split()))]
        for sid in r['source_ids']:
            tokens.extend([('source', sid), ('source_text', ' '.join(sources[sid]['text'].casefold().split()))])
        for token in tokens:
            require(token not in partitions or partitions[token] == split, 'split leakage: ' + token[0])
            partitions[token] = split
        require(set(r['scores']) == set(DIMS), 'rubric completeness')
        require(all(v is None or (type(v) is int and 0 <= v <= 2) for v in r['scores'].values()), 'score range/type')
    require({r['split'] for r in data['rows']} == SPLITS, 'missing split')
    return len(data['rows'])


def self_test():
    data = fixture()
    require(validate(data) == 9, 'fixture size')
    mutations = [lambda d: d.update(kind='empirical'),
                 lambda d: d['rows'][0]['scores'].update(support=3),
                 lambda d: d['rows'][0]['scores'].update(support=True),
                 lambda d: d['rows'][0]['scores'].pop('support'),
                 lambda d: d['rows'][0].update(split='test'),
                 lambda d: d['rows'][0].update(evidence_key_id='missing'),
                 lambda d: d['rows'][0].update(source_ids=['s2']),
                 lambda d: d['rows'][0].update(text=d['rows'][-1]['text']),
                 lambda d: d['keys'][0]['sources'][0].update(text=d['keys'][-1]['sources'][0]['text']),
                 lambda d: d['rows'].append(copy.deepcopy(d['rows'][0])),
                 lambda d: d['keys'][0]['sources'][0].update(rights=''),
                 lambda d: d['rows'][0].update(family_id=d['rows'][-1]['family_id'])]
    for mutation in mutations:
        bad = copy.deepcopy(data)
        mutation(bad)
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError('invalid fixture accepted')
    data['rows'][0]['scores']['support'] = None
    require(validate(data) == 9, 'explicit missing rejected')
    print(f'PASS: fixture + explicit missing + {len(mutations)} negative cases')


def canonical(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + '\n'


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--fixture', type=Path)
    p.add_argument('--validate', type=Path)
    a = p.parse_args()
    self_test()
    if a.fixture:
        raw = canonical(fixture()).encode('utf-8')
        a.fixture.write_bytes(raw)
        print('sha256:', hashlib.sha256(raw).hexdigest())
    if a.validate:
        print('validated rows:', validate(json.loads(a.validate.read_text(encoding='utf-8'))))
