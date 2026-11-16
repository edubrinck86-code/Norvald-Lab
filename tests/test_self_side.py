"""B3F (estudo 3, 16/11/2026): os mesmos itens e relações do B3, no campo lateral.

O estudo do formato comparou B3T (texto no campo lateral `own_previous_answer`) com
B3R (item declarado na lista `items`). Os dois ficam no mesmo bloco do contexto, então
o contraste misturava formato e status de item declarado. B3F isola o status: o
participante recebe exatamente os objetos JSON que o B3 põe na lista, mas no campo
lateral, e a lista de itens fica só com as opções.
"""
import json

import pytest

from norvald_lab.cli import demo_spec, derive_spec
from norvald_lab.runner import ExperimentRunner


def _sem_id(item):
    # id e metadata.contribution_id/provenance são UUIDs sorteados a cada semeadura.
    out = {k: v for k, v in item.items() if k not in {'id', 'metadata'}}
    out['metadata_keys'] = sorted(item.get('metadata', {}))
    return out


def _sem_fonte(rel):
    return {k: v for k, v in rel.items() if k not in {'id', 'source_id'}}


@pytest.mark.asyncio
async def test_self_side_shows_exactly_b3_items_and_relations_in_the_side_field(tmp_path):
    runner = ExperimentRunner(tmp_path)
    await runner.run(runner.prepare(demo_spec('source')), monitor_capacity=False)
    spec = derive_spec(tmp_path, 'source', 'lateral', 'self_side')
    assert spec['condition']['id'] == 'B3F'
    side = runner.prepare(spec)
    full = runner.prepare(derive_spec(tmp_path, 'source', 'self-full', 'self'))
    sides = [json.loads(r) for r in side.requests_json]
    fulls = [json.loads(r) for r in full.requests_json]
    assert len(sides) == len(fulls) > 0
    for s, f in zip(sides, fulls):
        assert s['agent_id'] == f['agent_id']
        me = s['agent_id']
        ctx = json.loads(s['context']['working_context'])
        b3 = json.loads(f['context']['working_context'])
        # A lista de itens e a de relações ficam como em B1: só opções, nada de autor.
        assert all(not item.get('author_id') for item in ctx['items'])
        assert all(not rel.get('author_id') for rel in ctx['relations'])
        assert [i['id'] for i in ctx['items']] == [i['id'] for i in b3['items'] if not i.get('author_id')]
        # O campo lateral traz exatamente os objetos do próprio participante que o B3 põe na lista.
        own_items = [i for i in b3['items'] if i.get('author_id') == me]
        own_rels = [r for r in b3['relations'] if r.get('author_id') == me]
        assert own_items and own_rels
        side_items, side_rels = ctx['own_previous_answer']['items'], ctx['own_previous_answer']['relations']
        # Os ids são UUIDs sorteados a cada semeadura (também no B3): compara tudo menos o id,
        # e confere que cada relação aponta para o item correspondente do mesmo campo.
        assert [_sem_id(i) for i in side_items] == [_sem_id(i) for i in own_items]
        assert [_sem_fonte(r) for r in side_rels] == [_sem_fonte(r) for r in own_rels]
        side_ids = [i['id'] for i in side_items]
        own_ids = [i['id'] for i in own_items]
        assert [side_ids.index(r['source_id']) for r in side_rels] == [own_ids.index(r['source_id']) for r in own_rels]
        # Nada dos pares, nenhum texto renderizado, e o resto do prompt é o mesmo do B3.
        assert 'peer_positions' not in ctx and 'text' not in ctx['own_previous_answer']
        assert len(s['context']['metadata']['source_observation_ids']) == 1
        assert s['instructions'] == f['instructions']
        assert s['shared_instructions'] == f['shared_instructions']
        assert s['context']['metadata']['lab_exposure_mode'] == 'self_side'
