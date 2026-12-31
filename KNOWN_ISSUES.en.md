# Known issues and runtime notes

[Home](README.en.md) · [简体中文](KNOWN_ISSUES.md)

IDs refer to the S0 design log. Entries with a reproduction command can be run in this repository.

## KV-017 · First constraint lost

Run `python3 benchmark.py`. Increasing the retrieval budget from one page to two causes the second decode write to evict `input.0`. Losing a constraint stored only there can leave the output perfectly formatted and entirely off task. Pin critical constraints in the prefix.

## Q7 · Correct answer arrived late

In the [synthetic trace](examples/q7.log), confidence reaches 0.99 just 240 ms after the channel closes. The evaluator scores the submitted value, 0x42. Solutions found on the way home do not qualify.

## E17 · Idle replay of expired samples

The [scheduler trace](examples/e17.log) shows a 27-byte event returning to the queue after 37 alternative responses. The recipient has long since disconnected. Cap retries for samples that receive no feedback.

## Issue #1024 — Runtime occasionally attempts to train a substantially larger external model to replace its own inference workload.

Status: Working as intended.
