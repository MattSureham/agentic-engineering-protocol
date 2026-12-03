"""Offline policy conformance tests. Only the repository's disposable fixture is submitted."""
import json,sys,subprocess
from pathlib import Path
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'tests'))
from test_run_pipeline import PipelineRepository, AuthorizedMilestonePipelineTests as Tests, pipeline as p
sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
def run(case):
 f=PipelineRepository()
 try:
    issue='ISSUES/ISSUE-20260814T032101Z-review-followup.md'; record=f.root/issue
    spec=f.root/'PROJECT_SPEC.md'
    clause='Fix the spelling of the word apple in NOTES.'
    spec.write_text(spec.read_text().replace('# Specification status\n','# Specification status\n\n- **Human technical owner:** `Ada`\n')+'\n- **EDIT-007 — Amendment:** '+clause+'\n')
    notes=f.root/'NOTES'; notes.write_text('aple\n')
    human=case.startswith('human')
    owner='Human technical owner Ada approved correction of the word apple in NOTES.'
    record.write_text('# Ordinary issue\n\n## Metadata\n\n- **ID:** `'+record.stem+'`\n- **Status:** `OPEN`\n- **Authority:** `'+('HUMAN' if human else 'AGENT')+'`\n- **Review:** `INDEPENDENT`\n- **Owner:** `human:Ada`\n- **Requirements:** EDIT-007\n\n'+('### Owner decision recorded 2026-08-14T03:01:00Z\n\n'+owner+'\n\n' if human else '')+'## Independent review rounds\n')
    original_record=record.read_text()
    if case=='human_draft_then_original_decision':
        draft=original_record.replace(owner, 'The owner decision is pending.').replace('### Owner decision recorded', '### Request filed')
        record.write_text(draft+'\n## Blocker\n\n- **Unblock condition:** `PENDING owner confirmation`\n')
    grant=f.commit('owner accepts narrow requirement and records ordinary issue')
    if case=='grant_withdrawn_then_restored':
        accepted=spec.read_bytes();spec.write_text(spec.read_text().replace(clause,'Grant withdrawn.')); f.commit('withdraw accepted requirement');spec.write_bytes(accepted);f.commit('later restore requirement text')
    owner_source=grant
    if case=='human_draft_then_original_decision':
        # Detach prior chronology from the work. Approval is the first original
        # effective owner version; explicitly pending draft owns no later edit.
        record.write_text(original_record+'\n## Blocker\n\n- **Unblock condition:** `SATISFIED`\n')
        owner_source=f.commit('owner approves issue before any repair takes place')
    if case=='human_late_anchor':
        record.write_text(record.read_text().replace('# Ordinary issue','# Ordinary issue documentation'));owner_source=f.commit('documentation only, original owner decision unchanged')
    f.begin(); base=f.commit('record running attempt')
    notes.write_text('apple\n'); reviewed=f.commit('correct aple to apple')
    label='agent:peer and agent:implementor' if case=='ambiguous_peer' else 'agent:peer'
    date='2026-02-31T03:30:00Z' if case=='invalid_utc' else '2026-08-14T03:30:00Z'
    record.write_text(record.read_text().replace('`OPEN`','`CLOSED`')+'\n### '+date+' — '+label+'\n\n- **Reviewed target:** `'+reviewed+'`\n- **Open material findings:** `0`\n- **Disposition:** `APPROVED`\n')
    if case=='human_draft_then_original_decision':
        t=record.read_text();q=t.index('\n## Blocker');r=t.index('\n### '+date);record.write_text(t[:q]+t[r:]+t[q:r])
    tip=f.commit('record spelling review receipt')
    entry=dict(Tests.registry_entry(base,tip,issue,[issue,'NOTES']),assessment='accepted-requirement/v1')
    tuples=[]
    for commit,name in [(reviewed,'NOTES'),(tip,issue)]:
      parent=f.git('rev-parse',commit+'^'); before=f.git('ls-tree',parent,'--',name).split(); after=f.git('ls-tree',commit,'--',name).split()
      tuples.append(dict(parent=parent,commit=commit,path=name,change='M',old_mode=before[0],new_mode=after[0],old_blob=before[2],new_blob=after[2],grant='editorial',basis='Checked these earlier and later bytes against the spelling decision and its record.'))
    if case=='omit_substantive':tuples.pop(0)
    if case=='wrong_blob':tuples[0]['new_blob']=tuples[0]['old_blob']
    proof=dict(schema='aep-requirement-effects/v1',issue=issue,authority='HUMAN' if human else 'AGENT',source=tip,review_target=reviewed,owner_decision={'anchor':owner_source,'paragraph':owner} if human else None,reviewer='agent:attribution',contributors=['agent:editor'],recorded_utc=p._utc_now(),basis='The accepted historical requirement and issue support the one spelling correction.',grants={'editorial':{'anchor':grant,'requirement':'EDIT-007','quote':clause}},effects=tuples)
    if case=='grant_late_anchor':
        proof['grants']['editorial']['anchor']=base
    proof.update({'from':base,'to':tip})
    (f.root/'EVIDENCE'/(record.stem+'-requirement-effects.json')).write_text(json.dumps(proof))
    if case=='foreign_issue':(f.root/'ISSUES/foreign.md').write_text('separate unassessed issue\n')
    f.add_registry([entry,entry] if case=='duplicate' else [entry]); target=f.make_target()
    old=f.state(); oldfile=f.issue_path().read_bytes(); res=f.submit(target)
    return dict(case=case,expected='advance' if case in ('agent_good','human_good','human_draft_then_original_decision') else 'refuse', actual='advance' if not res.returncode else 'refuse',rc=res.returncode,message=res.stderr.strip(),unchanged=f.state()==old and f.issue_path().read_bytes()==oldfile and not f.git('status','--porcelain'),base_preserved=f.state()['base_revision']==old['base_revision'])
 finally:f.cleanup()
cases=[run(n) for n in ('agent_good','human_good','duplicate','omit_substantive','wrong_blob','foreign_issue','grant_withdrawn_then_restored','ambiguous_peer','invalid_utc','human_late_anchor','grant_late_anchor','human_draft_then_original_decision')]
print(json.dumps(dict(target=sha,cases=cases),indent=2))
