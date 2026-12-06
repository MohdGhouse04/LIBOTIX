from pathlib import Path
import sys,json,re
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from jsonschema import Draft202012Validator, FormatChecker
from mock.app import app,SPEC,EX,UID,UID2,BASE
client=TestClient(app); W=BASE+'/workspaces/'+UID; C=W+'/cases/'+UID
H={'Idempotency-Key':'test-unique-case-001','X-CSRF-Token':'mock-only'}
def test_create_replay_and_conflict():
    b={'failure_ids':[UID,UID2]}
    r=client.post(W+'/cases',json=b,headers=H);assert r.status_code==202,r.text
    assert r.headers['X-Libotix-Mock']=='synthetic-only';assert client.post(W+'/cases',json=b,headers=H).json()==r.json()
    r=client.post(W+'/cases',json={'failure_ids':[UID2,UID]},headers=H);assert r.status_code==409
    assert client.post(W+'/cases',json=dict(b,status='REPORT_READY'),headers=H).status_code==422

def test_read_flows():
    for p in ['/repositories','/failures','/cases', '/source-connections']:
        assert client.get(W+p).status_code==200
    for p in ['/status','/evidence','/change-deltas','/target-symptoms','/factors','/evidence-links','/candidate-groups','/hypotheses','/experiments','/execution-attempts','/findings','/shared-findings','/recovery-candidates','/usage','/budget','/report']:
        r=client.get(C+p);assert r.status_code==200,(p,r.text)
    assert len(client.get(C+'/report').json()['entries'])==2

def test_stream_resume_and_terminal():
    r=client.get(C+'/events',headers={'Last-Event-ID':'2'});assert r.status_code==200
    assert re.findall(r'^id: (\d+)',r.text,re.M)==['3','4']
    for line in r.text.splitlines():
        if line.startswith('data: '):Draft202012Validator({'$ref':'#/components/schemas/ProgressEvent','components':SPEC['components']},format_checker=FormatChecker()).validate(json.loads(line[6:]))
    assert client.get(C+'/events',headers={'Last-Event-ID':'4'}).status_code==204
    assert client.get(C+'/events',headers={'Last-Event-ID':'99'}).status_code==409

def test_cancel_and_poll():
    r=client.post(C+'/cancel',json={'reason':'mock cancel'},headers={'Idempotency-Key':'cancel-fixture-001'});assert r.status_code==202,r.text
    assert client.get(C+'/status').json()['status']=='FINALIZING'
    assert 'CANCELLATION_ACCEPTED' in client.get(C+'/events').text

def test_errors_empty_and_concurrency():
    for s,code in [('denied',404),('stale',409),('quota',429),('unavailable',503),('invalid',422),('unauthenticated',401)]:
        r=client.get(C+'/report',headers={'X-Mock-Scenario':s});assert r.status_code==code;assert r.headers['content-type'].startswith('application/problem+json')
    assert client.get(W+'/failures',headers={'X-Mock-Scenario':'empty'}).json()['items']==[]
    r=client.patch(W+'/failures/'+UID,json={'priority':'HIGH'},headers={'Idempotency-Key':'priority-fixture-1','If-Match':'"old"'});assert r.status_code==412

def test_review_export_shape():
    p=C+'/recovery-candidates/'+UID+'/reviews'
    r=client.post(p,json=EX['ReviewRequest'],headers={'Idempotency-Key':'review-fixture-001','X-Mock-Scenario':'stale'});assert r.status_code==409
    r=client.post(p,json=EX['ReviewRequest'],headers={'Idempotency-Key':'review-fixture-002'});assert r.status_code==201
    r=client.post(C+'/exports',json=EX['ExportRequest'],headers={'Idempotency-Key':'export-fixture-001'});assert r.status_code==202
