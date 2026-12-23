# BlazeMeter guide


BlazeMeter runs the same JMeter plans from cloud load generators.
1. Upload the `.jmx` plan and any CSV data files.
2. Choose regions close to your users; split load across regions if needed.
3. Start with the load plan, compare with local results, then scale up.
4. Export the `.jtl` and analyse it with `python/analyze_results.py`.
See `blazemeter/` for example configuration shapes. Keep API keys in a
secret manager or CI secret store — never in this repo.
