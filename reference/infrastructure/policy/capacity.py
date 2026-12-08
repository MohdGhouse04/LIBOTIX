"""Offline design arithmetic, not billing enforcement or measured capacity."""
import json, pathlib
PROFILE=pathlib.Path(__file__).with_name('pilot-profile.json')
def evaluate(p):
    h=p['hosts']; a=p['assumptions']; days=p['days_in_month']; lim=p['limits']
    resources={'ocpu_hours':sum(x['ocpu'] for x in h)*24*days,'ram_gb_hours':sum(x['ram_gb'] for x in h)*24*days,'block_gb':sum(x['boot_gb']+x['additional_block_gb'] for x in h),'object_gb':sum(a[k] for k in ['retained_artifact_gb','backup_object_gb','other_object_gb']),'object_requests_month':a['object_requests_month'],'model_tokens_day_planning':a['cases_per_day']*a['tokens_per_case']}
    violations=[k for k,v in resources.items() if v<0 or v>lim[k]]
    qualified=p['free_only_account_verified'] and p['network_and_provider_terms_verified'] and p['incremental_cash_cap']==0
    return {'resources':resources,'violations':violations,'within_estimated_limits':not violations,'account_checks_recorded':qualified,'release_authorized':False,'note':'Arithmetic only; account, security, capacity, restoration, and release gates remain independent.'}
if __name__=='__main__':
    import copy
    p=json.loads(PROFILE.read_text())
    cases={'base':{},'high':{'cases_per_day':6,'retained_artifact_gb':12,'object_requests_month':40000},'spike':{'cases_per_day':10,'tokens_per_case':44000,'retained_artifact_gb':18,'object_requests_month':60000}}
    for name,over in cases.items():
        q=copy.deepcopy(p);q['assumptions'].update(over); print(name,json.dumps(evaluate(q),sort_keys=True))
