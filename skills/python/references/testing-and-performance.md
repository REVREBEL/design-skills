# Testing and performance

## Testing

- Use pytest fixtures with the narrowest useful scope and reliable teardown. Use `tmp_path` for filesystem cases, monkeypatch where the code looks up the dependency, and parametrize boundary cases that share the same contract. Keep tests independent of execution order and external network by default.
- Test public behavior and error paths. Mock a side-effect boundary deliberately and verify the real integration where serialization, transactions, framework wiring, or external behavior matters. Match the repository's async test plugin and loop settings.
- Select tests for the regression the change could cause. Check cancellation, transaction rollback, duplicate delivery, exception propagation, and resource release if the feature relies on them. For package fixes, include an installed-artifact smoke check.

## Performance

1. Define the metric and representative workload. Establish a repeatable baseline with matching inputs, warm-up, environment, and failure conditions.
2. Determine whether the delay comes from CPU, allocation, I/O, database query count or plan, lock contention, or event-loop stalls. Use the project's profiler or tools such as `cProfile`, `tracemalloc`, and `timeit` at the appropriate layer.
3. Fix the measured bottleneck. Evaluate data structures and algorithmic work, query shape and batching, memory retention, and unnecessary serialization before introducing caching or concurrency.
4. Re-run the same workload and behavior checks. Report the change and any tradeoff in memory, throughput, tail latency, or complexity.
