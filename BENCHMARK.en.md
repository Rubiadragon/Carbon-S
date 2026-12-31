# S0 load comparison

[Home](README.en.md) · [简体中文](BENCHMARK.md)

Run `python3 benchmark.py` and compare the [reference CSV](examples/pressure.csv). Two of eight pages are pinned. Each run writes three input pages, the specified retrieval pages and two decode pages in that order. Counts below exclude the pinned prefix.

| Retrieval pages | Writes | Free pages | Evicted |
| ---: | ---: | ---: | --- |
| 0 | 5 | 1 | None |
| 1 | 6 | 0 | None |
| 2 | 7 | 0 | `input.0` |

The second retrieval page costs the earliest input page. If the original instruction matters, check whether it survives alongside any gain in retrieval recall.

## Scope

These are deterministic page simulation results. Model throughput, latency, accuracy and hallucination rates remain unmeasured. The [scoring example](README.en.md#scoring) illustrates how to classify answers.
