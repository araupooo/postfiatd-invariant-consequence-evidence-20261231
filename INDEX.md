# Index

| Claim | Case | Expected | Source |
|---|---|---|---|
| tes failure to tec | tes-to-tec | tecINVARIANT_FAILED | ApplyContext.cpp:82-93 |
| tec failure escalates to tef | tec-to-tef | tefINVARIANT_FAILED | ApplyContext.cpp:82-93 |
| tef stable | tef-stays-tef | tefINVARIANT_FAILED | ApplyContext.cpp:82-93 |
| tec fee/seq/inclusion | tec-fee-claimed, tec-seq-consumed, tec-included | yes/yes/yes | decision table model |
| tef no fee/seq/inclusion | tef-no-fee, tef-no-seq, tef-not-included | no/no/no | ApplyContext.cpp:85-88 comment + model |
| All finalizers run | all-finalizers-run | 4 evaluated | ApplyContext.cpp:95-140 |
| Assert input | assert-input-classes | tes or tec claim | ApplyContext.cpp:145-160 |

Pin `0085a1ff885d6a446369cf73a4430f75af22be55`.
