"""Synthetic loopback-only UI mock. Never deploy. No real auth, provider or execution."""
from pathlib import Path
import json,re,copy
from fastapi import FastAPI,Request
from starlette.responses import JSONResponse,Response,RedirectResponse,StreamingResponse
import yaml
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parents[1]
SPEC=yaml.safe_load((ROOT/'contracts/openapi.yaml').read_text()); EX=json.loads((ROOT/'mock/examples.json').read_text())
app=FastAPI(title='LIBOTIX SYNTHETIC MOCK — NOT FOR DEPLOYMENT',docs_url=None,redoc_url=None,openapi_url=None)
ROUTES=[]; idem={}; cases={}; UID='10000000-0000-4000-8000-000000000001'; UID2='10000000-0000-4000-8000-000000000002'; BASE='/api/v1'; ETAG='"mock-v1"'
for path,methods in SPEC['paths'].items():
    pattern='^'+re.sub(r'\{([a-z_]+)\}',r'(?P<\1>[^/]+)',path)+'$'
    for method,o in methods.items():ROUTES.append((method.upper(),re.compile(pattern),o))
# Specific routes before parameterized routes
ROUTES.sort(key=lambda r:(r[1].pattern.count('(?P<'),-len(r[1].pattern)))
HEADERS={'X-Libotix-Mock':'synthetic-only','X-Request-ID':UID,'Cache-Control':'no-store'}

def problem(code,name):
    h=dict(HEADERS)
    if code in (429,503):h['Retry-After']='5'
    return JSONResponse({'type':'urn:libotix:problem:'+name,'title':name.replace('-',' '),'status':code,'request_id':UID},status_code=code,media_type='application/problem+json',headers=h)

def event_frames(case_id,after=0,cancel=False):
    states=['QUEUED','RUNNING','FINALIZING','REPORT_READY']; kinds=['CASE_PROGRESS','CANCELLATION_ACCEPTED' if cancel else 'EXPERIMENT_RECORDED','CASE_PROGRESS','REPORT_READY']
    for i,(status,kind) in enumerate(zip(states,kinds),1):
        if i<=after:continue
        payload=dict(EX['ProgressEvent'],case_id=case_id,sequence=i,status=status,kind=kind,message_code='MOCK_'+kind)
        yield f'id: {i}\nevent: case-progress\ndata: {json.dumps(payload)}\n\n'

@app.api_route('/api/v1/{path:path}',methods=['GET','POST','PUT','PATCH','DELETE'])
async def handle(path:str,request:Request):
    match=None
    for m,pattern,op in ROUTES:
        if request.method==m and (found:=pattern.fullmatch('/'+path)):
            match=(op,found.groupdict());break
    if not match:return problem(404,'not-found')
    op,params=match; oid=op['operationId']; scenario=request.headers.get('X-Mock-Scenario','success')
    if scenario in {'denied','stale','quota','unavailable','invalid','unauthenticated'}:
        code,name={'denied':(404,'not-found'),'stale':(409,'stale-verification'),'quota':(429,'quota-or-rate-limit'),'unavailable':(503,'temporarily-unavailable'),'invalid':(422,'invalid-request'),'unauthenticated':(401,'authentication-required')}[scenario];return problem(code,name)
    # Mock only validates shapes/preconditions; authentication is intentionally simulated.
    for p in op.get('parameters',[]):
        loc=p['in']; name=p['name']; value=params.get(name) if loc=='path' else request.headers.get(name) if loc=='header' else request.query_params.get(name)
        if value is None:
            if p.get('required') and name not in ('code','state'):
                return problem(428 if name=='If-Match' else 422,'precondition-required' if name=='If-Match' else 'invalid-request')
            continue
        if p['schema'].get('type')=='integer':
            try:value=int(value)
            except ValueError:return problem(422,'invalid-request')
        if not Draft202012Validator(p['schema'],format_checker=FormatChecker()).is_valid(value):return problem(422,'invalid-request')
        if name=='If-Match' and value!=ETAG:return problem(412,'precondition-failed')
    body=None; content=op.get('requestBody',{}).get('content',{}).get('application/json')
    if content:
        try:body=await request.json()
        except Exception:return problem(400,'malformed-request')
        if not Draft202012Validator(dict(content['schema'],components=SPEC['components']),format_checker=FormatChecker()).is_valid(body):return problem(422,'invalid-request')
    if oid=='streamCaseEvents':
        try:after=int(request.headers.get('Last-Event-ID',request.query_params.get('after','0')))
        except ValueError:return problem(422,'invalid-request')
        if after>4 or after<0:return problem(409,'stream-cursor-invalid')
        if after==4:return Response(status_code=204,headers=HEADERS)
        return StreamingResponse(event_frames(params['case_id'],after,cases.get(params['case_id'],{}).get('cancel',False)),media_type='text/event-stream',headers=dict(HEADERS,**{'X-Accel-Buffering':'no'}))
    code=next(int(k) for k in op['responses'] if k.startswith(('2','3')) and k!='204') if oid!='logout' else 204
    # SSE handled above; all remaining successes are selected from spec.
    res=op['responses'][str(code)]; h=dict(HEADERS)
    if 'ETag' in res.get('headers',{}):h['ETag']=ETAG
    if code==303:return RedirectResponse('/mock-login-complete',303,headers=h)
    if code==204:return Response(status_code=code,headers=h)
    if 'Location' in res.get('headers',{}):h['Location']=BASE+'/workspaces/'+params.get('workspace_id',UID)+'/cases/'+params.get('case_id',UID)
    if 'application/octet-stream' in res.get('content',{}):return Response(b'LIBOTIX SYNTHETIC FIXTURE ONLY',media_type='application/octet-stream',headers=h)
    data=copy.deepcopy(res['content']['application/json']['example']);key=request.headers.get('Idempotency-Key'); identity=(request.method,path,key); fingerprint=json.dumps(body,sort_keys=True)
    if key and identity in idem:
        oldfp,oldcode,olddata,oldh=idem[identity]
        if oldfp!=fingerprint:return problem(409,'idempotency-conflict')
        return JSONResponse(olddata,status_code=oldcode,headers=oldh)
    if oid=='createCase':data.update(id=UID,workspace_id=params['workspace_id'],failure_ids=body['failure_ids']);cases[UID]={'failure_ids':body['failure_ids'],'cancel':False}
    if oid=='cancelCase':cases.setdefault(params['case_id'],{})['cancel']=True;data.update(id=params['case_id'],status='FINALIZING',terminal_reason='MOCK_CANCELLED')
    if oid in ('getCase','getCaseStatus'):
        data['id']=params['case_id']; c=cases.get(params['case_id'],{})
        if c.get('cancel'):data.update(status='FINALIZING',terminal_reason='MOCK_CANCELLED')
        if oid=='getCase' and c.get('failure_ids'):data['failure_ids']=c['failure_ids']
    if oid=='getReport':data['case_id']=params['case_id'];data['entries']=[{'failure_id':fid,'finding_ids':[],'unresolved_symptom_ids':[],'limitations':['SYNTHETIC MOCK — no experiment executed'],'next_action':'Run real authorized investigation'} for fid in cases.get(params['case_id'],{}).get('failure_ids',[UID,UID2])];data['shared_findings']=[];data['candidate_ids']=[];data['freshness']='UNKNOWN'
    if scenario=='empty' and isinstance(data,dict) and 'items'in data:data={'items':[],'next_cursor':None}
    if key:idem[identity]=(fingerprint,code,data,h)
    return JSONResponse(data,status_code=code,headers=h)
