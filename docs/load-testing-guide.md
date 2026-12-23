# Load testing


Goal: prove the system meets latency and error targets at expected peak.
- Model real journeys (login, search, checkout), not just the home page.
- Ramp to peak over 5-10 minutes, hold steady 15-30 minutes.
- Pass bar example: p95 < 800 ms, error rate < 1%, no saturation trend.
