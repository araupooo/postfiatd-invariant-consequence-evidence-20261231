# postfiatd Invariant Consequence Evidence

Decision-table model against pinned `0085a1ff885d6a446369cf73a4430f75af22be55`. Contents REPORT.md INDEX.md harness.py verify_upstream.sh ci-evidence.md logs/ MANIFEST.sha256.

```sh
python3 harness.py
bash verify_upstream.sh
sha256sum -c MANIFEST.sha256
```
