# Performance measurement procedure

Framework 3.2.3. How to measure for the PERF controls that need numbers (modes T and R), and
for any performance claim (PERF-08). Required by the opt-in `performance` profile
(`python3 tools/catalog.py --profile performance`); in other profiles the PERF controls are
P2 and do not block completion. Decision D-043 in the framework repository's docs.

## Rules

1. **No numbers, no claim.** A finding or PASS that says code is fast, slow, faster, or
   slower records the measurements behind it. Reading code finds candidates; only
   measurement shows size.
2. **Compare like with like.** Measure the baseline commit and the changed commit (or the
   code before and after a proposed fix) on the same machine, with the same inputs, data
   volume, runtime versions, and settings, one after the other.
3. **Repeat.** Discard one warm-up run, then run each measurement at least 5 times. Report
   the median and the spread (minimum and maximum). If the spread is wider than the
   difference you are reporting, the result is inconclusive; say so.
4. **Built-in timers only.** Use the facilities listed below that ship with the runtime or
   the operating system, or benchmarks the project already has. Install nothing (the safe
   execution rules in FRAMEWORK.md still apply: no install scripts, cleaned environment).
5. **Local targets only.** Never benchmark a production, staging, or third-party service,
   and never generate load against one. Use a local build and test data.
6. **Record the environment.** Machine model or CPU, memory, operating system, runtime
   versions, power state (on battery or not), and anything else running heavily.

## Recording a measurement

Use `LOCAL_TEST` (a test or benchmark harness) or `LOCAL_RUNTIME` (running the application)
evidence. Put the numbers in `observed_result`, for example:

```json
{
  "kind": "LOCAL_RUNTIME",
  "reference": "review-output/2026-12-09-performance/perf/orders-list.txt",
  "observed_result": "GET /orders, 200 orders, 7 runs after 1 warm-up: baseline median 412 ms (398-447), change median 96 ms (91-104); 201 vs 2 queries",
  "summary": "N+1 in OrderList::render (src/orders.php:88) removed by one IN query; PERF-09 finding F-003 retested."
}
```

Keep raw output under `review-output/RUN/perf/`.

## Timers and profilers by runtime

| Runtime | Time | Memory | Profile |
|---|---|---|---|
| Any process (Linux, WSL) | `/usr/bin/time -v CMD` (elapsed time) | `/usr/bin/time -v` (maximum resident set size) | — |
| Any process (macOS) | `/usr/bin/time -l CMD` | `/usr/bin/time -l` (maximum resident set size) | — |
| Python | `python3 -m timeit`, `time.perf_counter()` | `tracemalloc` | `python3 -m cProfile -o out.prof` |
| Node.js | `performance.now()`, `process.hrtime.bigint()` | `process.memoryUsage()` | `node --cpu-prof` |
| PHP / WordPress | `hrtime(true)`, `microtime(true)` | `memory_get_peak_usage(true)` | WordPress `SAVEQUERIES` and `$wpdb->queries` for query counts and times on a local site |
| Rust | `std::time::Instant` | `/usr/bin/time` | `cargo bench` only if the project already has benchmarks |
| Browser | DevTools Performance panel, `performance.now()` | DevTools Memory panel | DevTools Performance panel; Lighthouse in DevTools |

`/usr/bin/time` is the system program, not the shell's `time` keyword; call it by its full
path. GNU `time -v` reports elapsed time only to 1/100 s. For commands that finish in under
a second, take memory from it but time each run with the runtime's clock, for example
`time.perf_counter()` around `subprocess.run`. Linux reports maximum resident set size in kilobytes, macOS in bytes. Some Linux images do not include it; record the gap instead of installing it.

## By control

- **PERF-09 (N+1 queries, missing indexes):** count queries per request on a local site or
  test database with realistic row counts (for WordPress, `define('SAVEQUERIES', true);` in a
  local `wp-config.php` and count `$wpdb->queries`). Report the count for 1, 10, and 100
  items; a count that grows with the item count is the N+1 signature.
- **PERF-10 (blocking work on event loops or UI threads):** time the handler or command
  with the blocking call, and measure whether other requests or UI events stall while it
  runs.
- **PERF-11 (bundle and asset weight):** measure an existing local production build; do not
  run an install to create one. Report each emitted JavaScript and CSS file's size raw and
  compressed (`gzip -c FILE | wc -c`) and the largest images, before and after.
- **PERF-14 (memory growth):** run the same workload repeatedly in one long-running local
  process and record peak or current memory after each round; steady growth across rounds
  is the signal.
- **PERF-06 (latency and memory against the baseline):** apply rules 2 and 3 to the main user
  paths and report both commits.
- **PERF-15 and PERF-07 (cost):** count calls to metered services and model tokens per
  request from logs or a local stub; do not send real paid traffic.
