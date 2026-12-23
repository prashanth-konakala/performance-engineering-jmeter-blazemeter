# Performance Engineering with JMeter and BlazeMeter

Plain-English examples for three kinds of performance test:

- **Load test** — expected everyday traffic: is it fast enough?
- **Stress test** — traffic well above expected: where does it break,
  and does it recover cleanly?
- **Capacity test** — step traffic up gradually: how much can one
  unit (instance / pod / node) handle before latency suffers?

## What is in here?

- `jmeter/` — load, stress, and capacity test plans (`.jmx`), plus
  example user data.
- `blazemeter/` — example cloud-run configuration for the same plans.
- `python/` — dependency-free analysis of JMeter result files (`.jtl`/CSV):
  throughput, error rate, and p50/p95/p99 latency.
- `docs/` — how to design each test type and read the results.
- `examples/` — a small sample result file to try the analysis on.

## Quick start

```bash
python3 python/analyze_results.py examples/sample_results.csv
python3 -m unittest discover -s tests -v

# Run a plan locally (requires Apache JMeter installed):
jmeter -n -t jmeter/load-test-plan.jmx -l results/load.jtl -e -o results/html
```

## Ground rules

- Test only systems you own or have written permission to test.
- Start small, watch the system while testing, and stop on real user impact.
- Record the exact build, data volume, and environment with every result —
  a number without context cannot be compared later.

## License

MIT — see [LICENSE](LICENSE).
