"""Add one causally pre-review documentation note to the existing calibrated positive fixture."""
import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
root = Path(sys.argv[1]).resolve()
target = subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True).strip()
src = root / "EVIDENCE/scope-history-repair/calibrated_controls.py"
text = src.read_text()
before='        old.put(f, NAME, ALPHA)'
assert text.count(before)==1
text=text.replace(before,"""        f.add_intervening_review(anchor,scope=[NAME],disposition="CHANGES_REQUIRED",material=1,
                                utc="2026-08-14T03:12:00Z",reviewer="agent:first-round-reviewer")
        f.commit("record earlier distinct review of uncorrected spelling")
        old.put(f, NAME, ALPHA)""")
before = '''        f.add_intervening_review(reviewed, scope=[NAME])'''
assert text.count(before)==1
text = text.replace(before, '''        f.git("switch","-c","documentation",reviewed)
        with issue.open("a") as writer:
            writer.write("\\nDocumentation: this is the paper trail for the spelling correction.\\n")
        side = f.commit("add informational issue note before review is recorded")
        f.git("switch","main")
''' + before)
before = '''        parents = []'''
assert text.count(before)==1
text = text.replace(before, '''        f.git("merge","--no-ff","-s","ours","documentation","-m","combine previously created documentation while retaining the accepted record")
        tip = f.git("rev-parse","HEAD")
        assert f.git("show","-s","--format=%P",tip).split() == [round_anchor,side]
        assert side in f.git("rev-list",round_anchor+".."+tip).splitlines()
        assert side not in f.git("rev-list","--ancestry-path",round_anchor+".."+tip).splitlines()
        parents = []''')
before='''basis=decision_basis + " " + review_basis, effects=effects)'''
assert text.count(before)==1
text = text.replace(before, '''basis=decision_basis + " " + review_basis + " Checked the concurrent documentation edit in " + side + ": informational only and authored before review, no changed decision or substantive file.", effects=effects)''')
before='        return row'
assert text.count(before)==1
text=text.replace(before,"""        row.update(merge_parents=f.git("show","-s","--format=%P",tip).split(), side=side,
                   side_parent=f.git("show","-s","--format=%P",side),
                   side_diff=f.git("diff",reviewed,side), round_contents=f.git("show",round_anchor+":"+m.INTERVENING_ISSUE),
                   tip_contents=f.git("show",tip+":"+m.INTERVENING_ISSUE),
                   history=f.git("log","--format=%H %P %s",base+".."+f.git("rev-parse","HEAD")))
        return row""")
start=text.index('        raw = [result_row(fifth.')
end=text.index('\n\nif __name__', start)
text=text[:start]+'''        case = calibrated("native_positive",m,old,h)
        print(json.dumps(dict(target=args.target,case=case),indent=2))
        return 0
'''+text[end:]
sys.argv=[str(src),str(root),target]
exec(compile(text,str(src),"exec"),dict(__file__=str(src),__name__="__main__"))
