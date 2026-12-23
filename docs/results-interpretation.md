# Reading results


- **Throughput** (req/s): work completed. Flat throughput + rising latency = saturation.
- **p95/p99 latency**: what slow users feel. Averages hide pain; percentiles show it.
- **Error rate**: split by status code and endpoint before concluding anything.
- Always compare against the previous run on the same environment and data.
