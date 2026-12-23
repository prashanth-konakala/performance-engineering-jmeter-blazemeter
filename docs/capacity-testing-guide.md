# Capacity testing


Goal: know how much traffic one unit handles, so scaling maths is honest.
- Test a single instance/pod in isolation with stepped load.
- Find the knee: the point where p95 rises sharply as throughput flattens.
- Capacity per unit x units, minus headroom (keep 30-40%), = safe peak.
- Re-run after major releases; capacity drifts as code changes.
