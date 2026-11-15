#!/usr/bin/env python3
import os,json,pathlib,hashlib,secrets,urllib.request,urllib.error,time
fixture=os.environ.get('FIXTURE_PROXY_ADDR','fixture:8080');b=os.environ['BASE_URL_GATEWAY'].rstrip('/');phase=os.environ['SMOKE_PHASE'];assert phase in ('boot','upgrade','redeploy');p=pathlib.Path(__file__).with_name('state-'+hashlib.sha256(b.encode()).hexdigest()[:16]+'.json');token=None
with urllib.request.urlopen(b+'/',timeout=40)as r:assert r.status==200 and b'rota' in r.read().lower()
def api(path,body=None,expected=200,method=None):
 h={'Content-Type':'application/json'}
 if token:h['Authorization']='Bearer '+token
 q=urllib.request.Request(b+'/api/v1/'+path,headers=h,data=None if body is None else json.dumps(body).encode(),method=method)
 try:r=urllib.request.urlopen(q,timeout=60)
 except urllib.error.HTTPError as e:r=e
 with r:code=r.code;raw=r.read()
 assert code==expected,f'{path} status {code}'
 return json.loads(raw) if raw else None
api('proxies',expected=401);api('auth/login',{'username':os.environ.get('ADMIN_USER','admin'),'password':'wrong-'+os.environ['ADMIN_PASSWORD']},expected=401)
token=api('auth/login',{'username':os.environ.get('ADMIN_USER','admin'),'password':os.environ['ADMIN_PASSWORD']})['token']
if p.exists():s=json.loads(p.read_text())
else:
 assert phase=='boot','missing boot proxy state; refusing to reseed'
 marker='railway-'+secrets.token_hex(8)
 api('settings',{'healthcheck':{'url':'http://'+fixture+'/health','status':200,'timeout':10}},method='PUT')
 proxy=api('proxies',{'address':fixture,'protocol':'http','tags':[marker]},expected=201);s={'id':proxy['id'],'marker':marker};p.write_text(json.dumps(s));p.chmod(0o600)
proxies=api('proxies?limit=100')['proxies'];item=next((x for x in proxies if x['id']==s['id']),None);assert item and item['address']==fixture and s['marker'] in item['tags'],'original proxy record missing'
if phase!='boot':assert int(item['requests'])>=1,'previous-phase proxy traffic counter not retained'
assert api('settings')['healthcheck']['url']=='http://'+fixture+'/health','settings did not persist'
assert api('proxies/'+str(s['id'])+'/test',{})['status']=='active','owned mock proxy health failed'
end=time.monotonic()+30
while time.monotonic()<end:
 if next(x for x in api('proxies?limit=100')['proxies'] if x['id']==s['id'])['status']=='active':break
 time.sleep(1)
else:raise AssertionError('proxy health state not committed')
api('proxies/reload',{})
print(json.dumps({'ok':True,'phase':phase,'gateway_ui_and_api':True,'proxy_record_settings_persisted':True,'owned_mock_health':True,'paired_proxy_traffic_exec_required':True}))
