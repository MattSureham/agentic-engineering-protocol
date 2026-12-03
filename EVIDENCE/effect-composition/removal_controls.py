"""Private mutations of genuine, already-committed receipts. No synthesis of authority."""
import concurrent.futures
import hashlib,json,os,subprocess,sys,tempfile
from pathlib import Path
import re
repo=Path(sys.argv[1]).resolve();candidate=sys.argv[2];out=Path(sys.argv[3]).resolve()
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
def run(where,*cmd,check=True):
 p=subprocess.run(cmd,cwd=where,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=check,env=env)
 return p
def git(w,*cmd):return run(w,'git',*cmd).stdout
root=Path(tempfile.mkdtemp(prefix='aep-real-removal-'));ref=root/'frozen'
run(root,'git','clone','-q','--no-hardlinks','--local',str(repo),str(ref));git(ref,'checkout','-q','--detach',candidate)
assert git(ref,'rev-parse','HEAD').decode().strip()==candidate
milestone='MILESTONE-20260918T064510Z-prompt-independent-discovery-v1'
issue='ISSUES/ISSUE-20260918T064510Z-prompt-independent-discovery.md'
blocks=re.compile(r'```json\s*(\{.*?\})\s*```',re.S)
def locate(s,field):
 return next((m,json.loads(m[1])) for m in blocks.finditer(s) if field in json.loads(m[1]))
def state(w):return locate((w/issue).read_text(),'base_revision')[1]
def patch(w,fun):
 p=w/issue;t=p.read_text();m,b=locate(t,'entries');fun(b)
 p.write_text(t[:m.start(1)]+json.dumps(b,indent=2)+t[m.end(1):])
def stamp(w):
 f=git(w,'ls-files','--cached','--others','--exclude-standard','-z').split(b'\0')[:-1]
 return {os.fsdecode(p):hashlib.sha256((w/os.fsdecode(p)).read_bytes()).hexdigest() for p in f if (w/os.fsdecode(p)).is_file()}
entries=locate((ref/issue).read_text(),'entries')[1]['entries']
assert len(entries)==4
labels=['A','B','scope','recovery'];cases=[]
for i,e in enumerate(entries):
 n=labels[i] if i<2 else ('recovery' if 'recovery-handover' in e['issue'] else 'scope')
 def remove(w,i=i):patch(w,lambda b:b['entries'].pop(i))
 cases.append((n+'-remove-entry',remove,'AEP-PIPE-SCOPE'))
 path='EVIDENCE/'+Path(e['issue']).stem+('-requirement-effects.json' if e.get('assessment') else '-attribution.json')
 def no_receipt(w,path=path):(w/path).unlink()
 cases.append((n+'-missing-receipt',no_receipt,'AEP-PIPE-SCOPE'))
 def lose_authority(w,issue_path=e['issue'],n=n):
  f=w/issue_path;text=f.read_text()
  if n in ('A','B'):
   marker='"state": "EFFECTIVE"';assert text.count(marker)==1
   text=text.replace(marker,'"state": "REJECTED"')
  elif n=='scope':
   text,count=re.subn(r'(?m)^Human technical owner `MattSureham` confirmed the run-10[^\n]*$', 'Original owner decision absent in this private control.',text);assert count==1
  else:
   text,count=re.subn(r'(?m)^- \*\*Requirements:\*\*[^\n]*$', '- **Requirements:** NONE',text);assert count==1
  f.write_text(text)
 cases.append((n+'-missing-or-rejected-authority',lose_authority,'AEP-PIPE-SCOPE'))
 original=json.loads((ref/path).read_text());assert original['effects']
 for id in original.get('grants',{}):
  def no_grant(w,id=id,path=path):
   f=w/path;d=json.loads(f.read_text());del d['grants'][id];f.write_text(json.dumps(d,indent=2)+'\n')
  cases.append((n+'-missing-grant-'+id,no_grant,'AEP-PIPE-SCOPE'))
 def hole(w,path=path):
  f=w/path;d=json.loads(f.read_text());d['effects'].pop(0);f.write_text(json.dumps(d,indent=2)+'\n')
 cases.append((n+'-remove-effect',hole,'AEP-PIPE-SCOPE'))
 def misbind(w,path=path):
  f=w/path;d=json.loads(f.read_text());r=d['effects'][0];r['new_blob']='f'*40 if r['new_blob']!='f'*40 else 'e'*40;f.write_text(json.dumps(d,indent=2)+'\n')
 cases.append((n+'-wrong-blob',misbind,'AEP-PIPE-SCOPE'))
def foreign(w):
 f=w/'scripts/run_pipeline.py';f.write_text(f.read_text()+'\n# Private unrelated same-file change after all reviewed effects.\n')
cases.append(('unassessed-new-effect-on-three-owner-file',foreign,'AEP-PIPE-SCOPE'))
def do(case):
 name,mutate,diagnostic=case;w=root/name;run(root,'git','clone','-q','--local',str(ref),str(w))
 mutate(w);git(w,'add','-A');git(w,'commit','-qm',name)
 target=git(w,'rev-parse','HEAD').decode().strip();prior=state(w);files=stamp(w)
 p=run(w,sys.executable,'scripts/run_pipeline.py','transition','--milestone',milestone,'--actor','agent:Codex-history-removal-controls','--to','AWAITING_PEER_REVIEW','--target',target,check=False)
 after=state(w);unchanged=files==stamp(w)
 err=p.stderr.decode();result=dict(case=name,candidate=candidate,mutation=target,exit=p.returncode,diagnostic=err.strip(),files_unchanged=unchanged,machine_state_unchanged=after==prior,base_revision=after['base_revision'],base_unchanged=prior['base_revision']==after['base_revision'],attempt=after['attempt'],state=after['state'])
 result['requirement_met']=p.returncode in (1,2) and diagnostic in err and unchanged and prior==after and after['attempt']==3 and after['state']=='IN_PROGRESS'
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(do,cases))
out.write_text(json.dumps(dict(target=candidate,workdir=str(root),results=results,summary=dict(cases=len(results),mismatches=[r['case'] for r in results if not r['requirement_met']])),indent=2)+'\n')
print(out,len(results),sum(not r['requirement_met'] for r in results))
