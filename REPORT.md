# Invariant-Failure Consequence Classification

## Scope

Decision-table model of invariant-check failure consequences. Synthetic stdlib model; does not execute postfiatd.

## Pinned source

Pin `0085a1ff885d6a446369cf73a4430f75af22be55`.

- `src/xrpld/app/tx/detail/ApplyContext.cpp:82-93` - `failInvariantCheck`: if result is tecINVARIANT_FAILED or tefINVARIANT_FAILED return tefINVARIANT_FAILED, else tecINVARIANT_FAILED. Comment: tef does NOT get included in a ledger.
- `src/xrpld/app/tx/detail/ApplyContext.cpp:95-140` - checkInvariantsHelper runs every finalizer (no short-circuit fold), logs, returns failInvariantCheck on failure or exception.
- `src/xrpld/app/tx/detail/ApplyContext.cpp:145-160` - checkInvariants asserts tesSUCCESS or tecCLAIM input.

Literal claim excerpt: "return (result == tecINVARIANT_FAILED || result == tefINVARIANT_FAILED) ? TER{tefINVARIANT_FAILED} : TER{tecINVARIANT_FAILED};" at ApplyContext.cpp:90-92. Case `tec-to-tef` expected tefINVARIANT_FAILED; PASS line in logs/harness.log.

## Decision table (model)

| Result | Fee claimed | Sequence consumed | Ledger included |
|---|---|---|---|
| tesSUCCESS | yes | yes | yes |
| tecINVARIANT_FAILED | yes | yes | yes |
| tefINVARIANT_FAILED | no | no | no |
| temMALFORMED | no | no | no |

Escalation: tes -> tec (first invariant failure, fee-only) -> tef (fee-only also fails, excluded). Stable at tef.

## Evidence

`python3 harness.py`; logs/, MANIFEST.sha256, INDEX.md, ci-evidence.md.
