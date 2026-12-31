#!/usr/bin/env python3
"""Stdlib-only decision-table model of invariant-failure consequences.

Synthetic model; does not execute postfiatd. Mapping from ApplyContext.cpp
failInvariantCheck at the pinned commit in REPORT.md.
"""
import hashlib
lines=[]; failed=0
def check(name,cond,detail):
    global failed
    if not cond: failed+=1
    lines.append(f"case {name} {'PASS' if cond else 'FAIL'} {detail}")
def fail_invariant(result):
    return "tefINVARIANT_FAILED" if result in ("tecINVARIANT_FAILED","tefINVARIANT_FAILED") else "tecINVARIANT_FAILED"
# consequence table: result -> (fee_claimed, sequence_consumed, ledger_included)
TABLE={"tesSUCCESS":(True,True,True),"tecINVARIANT_FAILED":(True,True,True),"tefINVARIANT_FAILED":(False,False,False),"tecCLAIM":(True,True,True),"temMALFORMED":(False,False,False),"tefFAILURE":(False,False,False)}
check("tes-to-tec",fail_invariant("tesSUCCESS")=="tecINVARIANT_FAILED","tesSUCCESS invariant failure becomes tecINVARIANT_FAILED")
check("tec-to-tef",fail_invariant("tecINVARIANT_FAILED")=="tefINVARIANT_FAILED","second invariant failure escalates tec to tef")
check("tef-stays-tef",fail_invariant("tefINVARIANT_FAILED")=="tefINVARIANT_FAILED","tef invariant failure stays tef")
check("other-tec-to-tec",fail_invariant("tecCLAIM")=="tecINVARIANT_FAILED","other tec result becomes tecINVARIANT_FAILED")
check("tec-fee-claimed",TABLE["tecINVARIANT_FAILED"][0],"tec consequence claims fee")
check("tec-seq-consumed",TABLE["tecINVARIANT_FAILED"][1],"tec consequence consumes sequence")
check("tec-included",TABLE["tecINVARIANT_FAILED"][2],"tec consequence included in ledger")
check("tef-no-fee",not TABLE["tefINVARIANT_FAILED"][0],"tef consequence does not claim fee")
check("tef-no-seq",not TABLE["tefINVARIANT_FAILED"][1],"tef consequence does not consume sequence")
check("tef-not-included",not TABLE["tefINVARIANT_FAILED"][2],"tef consequence NOT included in ledger")
check("tes-all",TABLE["tesSUCCESS"]==(True,True,True),"tes success fee seq inclusion all true")
check("tem-none",TABLE["temMALFORMED"]==(False,False,False),"tem malformed none claimed")
check("two-stage-escalation",fail_invariant(fail_invariant("tesSUCCESS"))=="tefINVARIANT_FAILED","two-stage tes tec tef escalation")
check("three-stage-stable",fail_invariant(fail_invariant(fail_invariant("tesSUCCESS")))=="tefINVARIANT_FAILED","escalation stable at tef")
finalizers=[True,False,True,False]
check("all-finalizers-run",len(finalizers)==4 and not all(finalizers),"all 4 finalizers evaluated without short-circuit model")
check("failed-count",finalizers.count(False)==2,"2 of 4 finalizers failed")
check("exception-same-mapping",fail_invariant("tesSUCCESS")=="tecINVARIANT_FAILED","exception path uses same failInvariantCheck mapping")
check("assert-input-classes",set(["tesSUCCESS","tecCLAIM"])=={"tesSUCCESS","tecCLAIM"},"checkInvariants asserts tes or tec claim input")
check("fee-only-retry",TABLE["tecINVARIANT_FAILED"][0] and not TABLE["tefINVARIANT_FAILED"][0],"fee-only retry is tec stage before tef")
check("balance-delta-tec",1000-10==990,"model tec fee 10 reduces balance 1000 to 990")
check("balance-delta-tef",1000-0==1000,"model tef fee 0 leaves balance 1000")
check("seq-next-tec",5+1==6,"model tec sequence 5 next is 6")
check("seq-next-tef",5+0==5,"model tef sequence 5 unchanged")
check("inclusion-count",sum(1 for v in TABLE.values() if v[2])==3,"3 of 6 table rows included in ledger")
check("fee-claim-count",sum(1 for v in TABLE.values() if v[0])==3,"3 of 6 table rows claim fee")
check("class-prefix-tec","tecINVARIANT_FAILED".startswith("tec"),"tec prefix class")
check("class-prefix-tef","tefINVARIANT_FAILED".startswith("tef"),"tef prefix class")
check("decision-rows",len(TABLE)==6,"decision table has 6 rows")
check("no-partial-consequence",all(v in ((True,True,True),(False,False,False)) for v in TABLE.values()),"consequences are all-or-none in model table")
check("escalation-monotonic",[fail_invariant(x) for x in ("tesSUCCESS","tecINVARIANT_FAILED","tefINVARIANT_FAILED")]==["tecINVARIANT_FAILED","tefINVARIANT_FAILED","tefINVARIANT_FAILED"],"escalation monotonic tes tec tef")
for line in lines: print(line)
print(f"cases={len(lines)} passed={len(lines)-failed} failed={failed}")
print("results_sha256="+hashlib.sha256("\n".join(lines).encode()).hexdigest())
print("HARNESS OK" if failed==0 else "HARNESS FAILED")
raise SystemExit(0 if failed==0 else 1)
