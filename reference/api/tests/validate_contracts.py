"""Offline structural checks; not a replacement for OpenAPI/AsyncAPI CLI meta-validation."""
from pathlib import Path
import csv,json,re,sys
import yaml
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parents[1]
FC=FormatChecker(); checked=0

def load(p):return yaml.safe_load(p.read_text()) if p.suffix=='.yaml' else json.loads(p.read_text())
def pointer(root,ref):
    assert ref.startswith('#/'),ref
    for key in ref[2:].split('/'):root=root[key.replace('~1','/').replace('~0','~')]
    return root

def walk(node,root):
    if isinstance(node,dict):
        if '$ref' in node:pointer(root,node['$ref'])
        for v in node.values():walk(v,root)
    elif isinstance(node,list):
        for v in node:walk(v,root)

def validate(schema,example,root,where):
    global checked
    try:
        Draft202012Validator(dict(schema, **{k:root[k] for k in ('components','$defs') if k in root}),format_checker=FC).validate(example)
    except Exception as e:raise AssertionError(f'{where}: {e}') from e
    checked+=1

ops={}; examples=load(ROOT/'mock/examples.json'); all_fr=set()
for filename in ('openapi.yaml','supervisor.openapi.yaml'):
    doc=load(ROOT/'contracts'/filename);walk(doc,doc);assert doc['openapi'].startswith('3.1.')
    for name,schema in doc['components']['schemas'].items():
        Draft202012Validator.check_schema(schema);validate(schema,examples[name],doc,name)
    for path,methods in doc['paths'].items():
        assert all(re.fullmatch(r'[a-z0-9-]+|\{[a-z_]+\}',seg) for seg in path.strip('/').split('/')),path
        for method,op in methods.items():
            oid=op['operationId'];assert oid not in ops,oid;ops[oid]=op
            assert 'security'in op and op['x-auth-rule'] and op['x-roles']
            assert op['x-fr'] or op['x-asr'];all_fr.update(op['x-fr'])
            assert set(re.findall(r'\{(.*?)\}',path))=={p['name'] for p in op['parameters'] if p['in']=='path'}
            for p in op['parameters']:
                if p['in']=='path':assert p['required']
                validate(p['schema'],p['example'],doc,oid+':'+p['name'])
            for requirement in op['security']:
                assert set(requirement)<=set(doc['components']['securitySchemes'])
            if not op['security']:assert oid in ('beginLogin','finishLogin')
            if filename.startswith('supervisor'):assert op['security']==[{'WorkerMTLS':[],'AttemptCapability':[]}]
            if method in ('post','patch','put') and op['x-roles'] not in ('github','worker'):
                assert 'CSRF' in op['security'][0]
                if oid!='logout':assert any(p['name']=='Idempotency-Key' for p in op['parameters'])
            for container in [op.get('requestBody',{})]+list(op['responses'].values()):
                if '$ref' in container:container=pointer(doc,container['$ref'])
                for media,entry in container.get('content',{}).items():
                    if 'example' in entry:validate(entry['schema'],entry['example'],doc,oid+':'+media)
            assert 'application/problem+json' in pointer(doc,op['responses']['422']['$ref'])['content']
    print(f'PASS {filename}: {sum(len(x) for x in doc["paths"].values())} operations, refs, DTO/example checks')
with (ROOT/'docs/traceability.csv').open() as f:trace=list(csv.DictReader(f))
assert len(trace)==45 and len({r['Acceptance test'] for r in trace})==45
assert {r['FR'] for r in trace}==all_fr
for row in trace:assert all(oid in ops and row['FR'] in ops[oid]['x-fr'] for oid in row['Contract operations (observability/trigger; behavior still requires integration tests)'].split('; '))
rows=load(ROOT/'docs/operations.json');assert {r['id'] for r in rows}==set(ops);assert all(r['roles']==ops[r['id']]['x-roles'] and r['rule']==ops[r['id']]['x-auth-rule'] for r in rows)
text=(ROOT/'docs/auth-matrix.md').read_text();assert all('| '+oid+' |' in text for oid in ops)
print('PASS 45 FR/AT mappings; all HTTP operations mapped to auth matrix and source driver')
asyncapi=load(ROOT/'contracts/asyncapi.yaml');walk(asyncapi,asyncapi);events=load(ROOT/'schemas/events.json');walk(events,events)
for n,m in asyncapi['components']['messages'].items():
    assert m['payload']==events['$defs'][n]
    Draft202012Validator.check_schema(m['payload']);validate(m['payload'],m['examples'][0]['payload'],events,n)
print(f'PASS {len(events["$defs"])} event schemas and AsyncAPI parity')
for filename in ('ai-gateway.json','domain-contracts.json'):
    root=load(ROOT/'schemas'/filename);walk(root,root)
    for s in root['$defs'].values():Draft202012Validator.check_schema(s)
    print(f'PASS {filename}: {len(root["$defs"])} schema definitions and local refs')
gw=load(ROOT/'schemas/ai-gateway.json');bad={'kind':'HYPOTHESIS','factor_description':'fixture','target_symptom_ids':['10000000-0000-4000-8000-000000000001'],'evidence_ids':['10000000-0000-4000-8000-000000000001'],'prediction':'test','intervention_description':'revert','verdict':'SUPPORTED'}
assert not Draft202012Validator({'$ref':'#/$defs/HypothesisProposal','$defs':gw['$defs']}).is_valid(bad)
assert not Draft202012Validator({'$ref':'#/$defs/CaseCreate','$defs':load(ROOT/'schemas/domain-contracts.json')['$defs']}).is_valid({'failure_ids':bad['target_symptom_ids'],'status':'REPORT_READY'})
print('PASS negative schema examples: forged verdict and client-owned case status rejected')
print(f'PASS {checked} schema/example validation instances; {len(ops)} unique HTTP operations')
for n,ex in load(ROOT/'mock/gateway-examples.json').items():validate(gw['$defs'][n],ex,gw,n)
print('PASS 11 gateway schema examples; total example validations:',checked)
