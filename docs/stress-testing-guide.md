# Stress testing


Goal: find the breaking point and check recovery.
- Increase load in steps beyond expected peak until errors or latency spike.
- Watch queues, connection pools, and downstream limits — note which saturates first.
- Stop the test and confirm the system recovers without manual intervention.
- Never stress-test production without explicit approval and a stop plan.
