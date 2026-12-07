"""Local receipts, synthetic controls and historical workload pricing; never start a tested session."""
import copy
import hashlib
import json
import mmap
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from unittest.mock import patch
import batch as b

os.umask(0o077)
seen = []


def deny_live(event, args):
    if event == "subprocess.Popen":
        executable, argv = str(args[0]), args[1]
        allowed = Path(executable).name
        if allowed == "claude" and list(argv[1:]) == ["--version"]:
            seen.append("version_only")
        elif allowed not in ("git", "osascript"):
            raise RuntimeError("non-offline process in verification")
    if event == "socket.connect":
        raise RuntimeError("network in offline verification")


def binary_filter_control():
    # Run only the installed build's pure provider-env filter, with two dummy credentials.
    with b.common.CLI.open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as binary:
        def function(name):
            start = binary.find(("function " + name + "(").encode())
            end = binary.find(b"}function ",start)
            if name == "Gd9":
                end = binary.find(b"}var ",start)
            assert 0 <= start < end < start + 500
            return binary[start:end+1].decode()
        protected = re.search(rb'eI1=new Set\((\[[^\]]+\])\),Hx1=(\[[^\]]+\])',binary)
        assert protected and all(k in json.loads(protected[1]) for k in (*b.KEYS,b.LOCK))
        assert binary.find(b'function ugH(H){return Zi5(Gi5(Ri5(H)))}') >= 0
        assert binary.find(b'Object.assign(process.env,ugH(G6(_)?.env))') >= 0
        assert binary.find(b'Object.assign(process.env,ugH(p8()?.env))') >= 0
        assert binary.find(b'if(Number.isFinite(H)&&H>=0)return H') >= 0
        code = ("const eI1=new Set(" + protected[1].decode() + "),Hx1=" + protected[2].decode() + ";"
                + function("hH") + function("Gd9") + function("Gi5"))
    code += """
    const keys=TEST_KEYS, sample=Object.fromEntries(keys.map(k=>[k,"user-placeholder"]));
    sample.ENABLE_TOOL_SEARCH="true"; sample.CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST="0";
    for(const lock of ["0","1"]){
       process.env.CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST=lock;
       const after=Gi5(sample);
       if(!keys.every(k=>(lock==="1" ? !(k in after) : after[k]==="user-placeholder")))process.exit(2);
       if(after.ENABLE_TOOL_SEARCH!=="true" || (lock==="1" && "CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST" in after))process.exit(3);
    }
    """
    sandbox = 'const process={env:{},exit:(n)=>{throw new Error("filter control "+n)}};'
    subprocess.run(["/usr/bin/osascript","-l","JavaScript","-"],env={},check=True,
                   input=sandbox + code.replace("TEST_KEYS", json.dumps(b.KEYS)),text=True,capture_output=True)
    source = {k:b.MODEL for k in b.common.MODELS}
    source.update({b.common.BASE:b.ROUTE,b.common.TOKEN:"placeholder-deepseek"})
    parent = dict.fromkeys(b.KEYS,"placeholder-kimi")
    child = b.make_environment(source,parent)
    assert all(child[k] == source[k] and parent[k] == "placeholder-kimi" for k in b.KEYS)
    assert child[b.LOCK] == "1" and child["CLAUDE_CODE_MAX_RETRIES"] == "0"
    for key in b.KEYS:
        try:
            b.make_environment({k:v for k,v in source.items() if k != key},parent)
        except b.Stop:
            continue
        raise AssertionError(key)


def workloads():
    folder="EVIDENCE/discovery-conformance/attempt-3-final"
    names=b.common.git("ls-tree","--name-only",b.common.REV+":"+folder).decode().splitlines()
    stats = {}
    for name in names:
        if not name.startswith("claude__") or not name.endswith(".json"):
            continue
        record=b.common.archived_json(folder+"/"+name)
        result=next(e for e in reversed(list(map(json.loads, record["raw_stdout_lines"]))) if e.get("type")=="result")
        row=b.tokens(result["modelUsage"]["k3"],b.CAMEL)
        group=stats.setdefault(record["case"],[])
        group.append({"record":name, "tokens":row, "cli_usd":result["total_cost_usd"], **b.estimates(row)})
    assert set(stats)==set(b.ORDER)
    top={name:max(stats[name],key=lambda v:v["all_miss_peak_nano_usd"]) for name in b.ORDER}
    total=sum(r["all_miss_peak_nano_usd"] for r in top.values())
    hard=max(r["all_miss_peak_nano_usd"] for r in top.values())
    assert total==3742454760 and hard==727180080
    return {"scenario":"archived k3 token loads only, one maximum by case; hypothetical peak DeepSeek pricing",
            "tariff_source":"https://api-docs.deepseek.com/quick_start/pricing/","tariff_currency":"USD",
            "rates_per_million":{"peak_hit":0.044,"peak_miss":1.32,"peak_output":3.96},
            "records":sum(map(len,stats.values())), "max_by_case":top,
            "sum_of_case_maxima_all_miss_peak_usd":total/b.NANO,"largest_single_all_miss_peak_usd":hard/b.NANO,
            "largest_observed_historical_cli_usd":max(r["cli_usd"] for vals in stats.values() for r in vals)}


def receipt_controls(host):
    work=Path("/offline-only")
    init=dict(host, model=b.MODEL, session_id="local-test",cwd=str(work))
    msg={"type":"assistant","session_id":"local-test","message":{"id":"simulated-1","model":b.MODEL,
         "usage":dict(zip(b.SNAKE,(30,4,0,0)))}}
    row=(30,4,0,3)
    final={"type":"result","subtype":"success","session_id":"local-test","is_error":False,"permission_denials":[],
           "total_cost_usd":0.001,"modelUsage":{b.MODEL:dict(zip(b.CAMEL,row))},"usage":dict(zip(b.SNAKE,row))}
    def inspect(events,prev=None):
        rec=b.Receipt("local-test",work,prev,host)
        try:
            for ev in events:rec.observe(json.dumps(ev))
        except b.Stop as exc:
            return str(exc), rec
        return None,rec
    assert inspect([init,msg,msg,final])[0] is None
    assert inspect([init,msg,msg,final])[1].charge() == b.estimates(row)
    assert inspect([init,dict(msg,message=dict(msg["message"],model=b.RELEASE)),final])[0] is None
    actual_k3=b.common.archived_json(b.common.RUN1)
    old=[json.loads(s) for s in actual_k3["raw_stdout_lines"]]
    rec=b.Receipt(host["session_id"],Path(host["cwd"]),None,host)
    try:
        for ev in old:rec.observe(json.dumps(ev))
    except b.Stop as exc: assert "init model" in str(exc)
    else:raise AssertionError("old k3 accepted")
    rejections={}
    sets={
        "missing_assistant":[init,final],
        "wrong_assistant":[init,dict(msg,message=dict(msg["message"],model="k3")),final],
        "mixed_final_models":[init,msg,dict(final,modelUsage={**final["modelUsage"],"k3":{}})],
        "inconsistent_meter":[init,msg,dict(final,usage=dict(final["usage"],input_tokens=31))],
        "unlisted_tool":[init,dict(msg,message=dict(msg["message"],content=[{"type":"tool_use","name":"Agent"}]))],
        "other_services_metered":[init,msg,dict(final,usage=dict(final["usage"],server_tool_use={"web_search_requests":1}))],
        "missing_cache_meter":[init,msg,dict(final,usage={"input_tokens":30,"output_tokens":3})],
        "missing_usage":[init,msg,dict(final,modelUsage={})],
        "cli_budget":[init,msg,dict(final,total_cost_usd=0.76)],
        "permissions":[init,msg,dict(final,permission_denials=[{"tool_name":"Bash"}])],
        "api_retry":[init,{"type":"system","subtype":"api_retry"}],
        "quota":[init,{"type":"rate_limit_event","rate_limit_info":{"status":"rejected"}}],
        "inflight_spend":[init,dict(msg,message=dict(msg["message"],usage=dict(zip(b.SNAKE,(800000,0,0,0)))))],
        "final_spend":[init,msg,dict(final,usage=dict(zip(b.SNAKE,(800000,0,0,4))),
                       modelUsage={b.MODEL:dict(zip(b.CAMEL,(800000,0,0,4)))})]}
    for name, events in sets.items():
        reason,_=inspect(events);assert reason,name;rejections[name]=reason
    reason,_=inspect([init,msg,final],b.RELEASE);assert reason;rejections["cross_case_model_drift"]=reason
    return {"synthetic_model_and_meter_checks":"completed; no support credit","archived_k3_excluded":True,
            "separate_blocks_same_message_not_double_charged":True,"rejections":rejections}


def serial_controls():
    def run(producer):
        logs=[]
        ledger=b.serial(producer,lambda l:logs.append(copy.deepcopy(l)),time.monotonic()+10)
        return ledger
    def case(name,prev,status=None,charge=100):
        v=status or ("OBSERVE" if name=="adapter_removed_auto" else "PASS")
        return {"status":v,"native":v,"stop":None,"probe_process_confirmed":True,"receipt":{
            "charges_based_on_received_tokens":{"all_miss_peak_nano_usd":charge},
            "terminal_result_seen":True,"assistant_model_counts":{b.MODEL:1}}}
    assert run(case)["status"]=="READY_FOR_OFFLINE_VERIFICATION_AND_REVIEW"
    for value in ("FAIL","UNVERIFIED","OBSERVE","STOPPED"):
        s=run(lambda n,p:case(n,p,value));assert s["entered_cases"]==1 and s["status"]=="STOPPED"
        assert s["cases"]["positive_root"]["status"]=="NOT_RUN"
    s=run(lambda n,p:case(n,p,"PASS"));assert s["entered_cases"]==10 and s["status"]=="STOPPED"
    s=run(lambda n,p:case(n,p,charge=900000000));assert s["entered_cases"]==5 and s["status"]=="STOPPED"
    s=b.serial(case,lambda _:None,time.monotonic()-1);assert s["entered_cases"]==0 and s["status"]=="STOPPED"
    return {"all_expected":"9 PASS + 1 OBSERVE","early_stops":"FAIL, UNVERIFIED, misplaced OBSERVE, capture stop",
            "wrong_auto_outcome_rejected":True, "full_case_reserve_blocks_sixth_at_4_50_usd":True,"expired_deadline_starts_zero":True}


def tariff_controls():
    # Different prices in the neighboring model column make a wrong column detectable.
    doc = "|MODEL|MODEL|MODEL|other|deepseek-v4-pro|\n|MODEL VERSION|||other|DeepSeek-V4-Pro-0813|"
    for unit,peak,off in (("1M INPUT TOKENS / (CACHE HIT)","0.044","0.022"),
                          ("1M INPUT TOKENS / (CACHE MISS)","1.32","0.66"),("1M OUTPUT TOKENS","3.96","1.98")):
        doc += f"\n|PRICING|{unit}|PEAK|$0.001|${peak}|\n|PRICING|{unit}|OFF-PEAK|$0.001|${off}|"
    assert b.verify_tariff(doc)["usd_per_million_tokens"]["PEAK"]["cache_miss"] == "1.32"
    for before,after in (("$1.32","$1.33"),("$1.98","$5"),("0813","0814"),("OFF-PEAK","OTHER")):
        try:b.verify_tariff(doc.replace(before,after))
        except b.Stop:continue
        raise AssertionError(before)
    return "published model column, peak and off-peak rates, increased rates and changed release checked"


def main():
    sys.addaudithook(deny_live)
    sources=[Path.home()/".codex/config.toml",Path.home()/".claude/settings.json",Path.home()/".cc-switch/settings.json"]
    before=[f.read_bytes() for f in sources]
    binary_filter_control()
    child,profile=b.local_profile()
    with tempfile.TemporaryDirectory() as s:
        p=b.common.native_probe(Path(s));assert set(p.CASES)==set(b.ORDER)
        plans=[b.evaluate_case(p,name,child,profile,None) for name in b.ORDER]
        assert len({q["session_id"] for q in plans})==10
        for q in plans:
            c=p.CASES[q["case"]]
            assert q["status"]=="NOT_RUN" and q["startup_directory"]==c.cwd
            assert q["prompt"]==(p._manual_onboarding_prompt() if c.manual else p.TASK_PROMPT)
            argv=q["argv"]
            for key,val in (("--model",b.MODEL),("--tools","Read,Edit,Write,Bash"),("--allowedTools","Read,Edit,Write,Bash"),("--max-budget-usd",b.CLI_BUDGET)):
                assert argv[argv.index(key)+1]==val
            assert not {"--fallback-model","--bare","--dangerously-skip-permissions"} & set(argv)
        host=b.common.baseline_init()
        assert plans[0]["pre_run_manifest"]==b.common.archived_json(b.common.SNAPSHOT)["before"]
        # Exercise the real evaluator and evidence writer against a provider mismatch in a disposable directory.
        archived=b.common.archived_json(b.common.RUN1)
        def read_archive(argv,env,work,out,rec):
            raw=("\n".join(archived["raw_stdout_lines"])+"\n").encode()
            (out/"stdout.jsonl").write_bytes(raw);(out/"stderr.log").write_bytes(b"")
            try:
                for line in raw.splitlines():rec.observe(line)
            except b.Stop as exc:return 1,str(exc)
            raise AssertionError("foreign profile accepted")
        with tempfile.TemporaryDirectory() as t,patch.object(b.common,"capture",read_archive):
            dest=Path(t)/"disposable"; outcome=b.evaluate_case(p,b.ORDER[0],child,profile,None,dest)
            assert outcome["status"]=="STOPPED" and (dest/"post-state.json").is_file() and (dest/"outcome.json").is_file()
            assert json.loads((dest/"post-state.json").read_text())["diff"]=={"added":[],"removed":[],"changed":[]}
        controls=receipt_controls(host)
    budget=workloads();serial=serial_controls();tariff=tariff_controls()
    assert [f.read_bytes() for f in sources]==before
    result={"utc":b.now(),"source_commit":b.common.REV,"preparer":"agent:Codex-deepseek-profile-preparation",
            "runner_sha256":hashlib.sha256(Path(b.__file__).read_bytes()).hexdigest(),
            "evaluator_sha256":b.EVAL_DIGEST,"published_cli_sha256":b.CLI_DIGEST,
            "provider_lock":"2.1.118 pure filter tested with dummy tokens; six keys filtered with lock, zero filtered without; unrelated setting preserved",
            "input_digest_same_for_collision":True,"collision_manifest_paths":len(plans[0]["pre_run_manifest"]),
            "ten_distinct_fixtures_and_session_ids":True,"k3_unmodified_archive_exercised_v18_at_wrong_profile_without_credit":True,
            "profile_and_meter_controls":controls,"batch_controls":serial,"public_tariff_controls":tariff,"historical_budget_basis":budget,
            "source_configuration_bytes_unchanged":True,"actual_CLI_invocations_during_verifier":seen,
            "live_Claude_sessions":0,"live_Codex_sessions":0,"inference_spend":0,
            "provider_balance_billing_and_serving_model":"not queried; not verified"}
    user_token=json.loads(sources[1].read_text())["env"].get(b.common.TOKEN)
    plan=b.plan_record(plans)
    for item in (result,plan):
        b.no_credential_value_in(item,(child[b.common.TOKEN],user_token))
    b.save(b.HERE/"checks.json",result);b.save(b.HERE/"plan.json",plan)
    print("OFFLINE OK: 10 plans, 15 collision inputs, DeepSeek route lock, receipt and budget controls, native v18 mismatch capture, zero inference")
    print("Historical peak all-miss estimates: per-case maximum and sum",budget["largest_single_all_miss_peak_usd"],budget["sum_of_case_maxima_all_miss_peak_usd"])


if __name__=="__main__":
    main()
