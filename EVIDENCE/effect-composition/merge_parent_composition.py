"""Two spelling decisions contributing independent edges of the same clean merge."""
import json,sys,subprocess
from pathlib import Path
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'tests'))
from test_run_pipeline import PipelineRepository, AuthorizedMilestonePipelineTests as T, pipeline as p
def run(mode):
 f=PipelineRepository()
 try:
    notes=f.root/'NOTES'; raw='aple\n1\n2\n3\nbannana\n';notes.write_text(raw)
    spec=f.root/'PROJECT_SPEC.md'; src=spec.read_text().replace('# Specification status\n','# Specification status\n\n- **Human technical owner:** `Ada`\n')
    registry=[];cases=[]
    for n,string in enumerate(('apple','banana')):
        requirement='EDIT-00'+str(n); clause='Correct '+string+' in NOTES.'
        src+='\n- **'+requirement+' — Spelling:** '+clause+'\n'
        issue='ISSUES/ISSUE-20260814T04300'+str(n)+'Z-spelling-'+string+'.md';record=f.root/issue
        record.write_text('# Ordinary independent issue\n\n## Metadata\n\n- **ID:** `'+record.stem+'`\n- **Status:** `OPEN`\n- **Authority:** `AGENT`\n- **Review:** `INDEPENDENT`\n- **Owner:** `agent:editor`\n- **Requirements:** '+requirement+'\n\n## Independent review rounds\n')
        cases.append((issue,requirement,clause))
    spec.write_text(src); (f.root/'EVIDENCE/track').write_text('retained')
    grant=f.commit('record separate decisions on each identified misspelling')
    f.begin(); base=f.commit('record running attempt')
    f.git('switch','-c','spelling-b');notes.write_text(raw.replace('bannana','banana'));right=f.commit('correct banana')
    f.git('switch','main');notes.write_text(raw.replace('aple','apple'));left=f.commit('correct apple')
    f.git('merge','--no-ff','-m','merge independent spelling corrections','spelling-b');merge=f.git('rev-parse','HEAD')
    def effect(parent,commit,path,detail):
        before=f.git('ls-tree',parent,'--',path).split(); after=f.git('ls-tree',commit,'--',path).split()
        return dict(parent=parent,commit=commit,path=path,change='M',old_blob=before[2],new_blob=after[2],old_mode=before[0],new_mode=after[0],grant='spelling',basis=detail)
    for n,(issue,requirement,clause) in enumerate(cases):
        record=f.root/issue
        record.write_text(record.read_text().replace('`OPEN`','`CLOSED`')+'\n### 2026-08-14T04:30:00Z — agent:peer\n\n- **Reviewed target:** `'+merge+'`\n- **Open material findings:** `0`\n- **Disposition:** `APPROVED`\n')
        tip=f.commit('record applicable approved spelling review')
        work=(left,right)[n];other=(right,left)[n]
        rows=[effect(base,work,'NOTES',clause),effect(other,merge,'NOTES',clause),effect(f.git('rev-parse',tip+'^'),tip,issue,'Only materializes the review of this spelling correction.')]
        if n==1 and mode=='missing_merge_parent': rows.pop(1)
        if n==1 and mode=='conflicting_merge_parent':rows.append(effect(right,merge,'NOTES','Inconsistent second claim on the same effect.'))
        registry.append(dict(T.registry_entry(base,tip,issue,[issue,'NOTES']),assessment='accepted-requirement/v1'))
        proof=dict(schema='aep-requirement-effects/v1',issue=issue,authority='AGENT',source=tip,review_target=merge,owner_decision=None,reviewer='agent:assessor',contributors=['agent:editor'],recorded_utc=p._utc_now(),basis='Independently examined the spelling and all relevant parents.',grants={'spelling':{'anchor':grant,'requirement':requirement,'quote':clause}},effects=rows)
        proof.update({'from':base,'to':tip});(f.root/'EVIDENCE'/(record.stem+'-requirement-effects.json')).write_text(json.dumps(proof))
    f.add_registry(registry);target=f.make_target();before=f.state();issuebytes=f.issue_path().read_bytes()
    result=f.submit(target)
    row=dict(mode=mode,expected='advance' if mode=='positive' else 'refuse',actual='advance' if not result.returncode else 'refuse',code=result.returncode,stderr=result.stderr,base_preserved=f.state()['base_revision']==before['base_revision'],unchanged=f.issue_path().read_bytes()==issuebytes and f.state()==before and not f.git('status','--porcelain'),merge=merge)
    if not result.returncode:
        evidence=json.loads((f.root/f.state()['verification_evidence'][-1]).read_text())
        exclusion=next(x for x in evidence['scope_exclusions'] if x['path']=='NOTES');row['merge_owners']={e['parent']:exclusion['covering'][e['covering_index']]['issue'] for e in exclusion['effects'] if e['commit']==merge}
        assert row['merge_owners']=={right:cases[0][0],left:cases[1][0]}
    return row
 finally:f.cleanup()
sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
print(json.dumps({'target':sha,'cases':[run(mode) for mode in ('positive','missing_merge_parent','conflicting_merge_parent')]},indent=2))
