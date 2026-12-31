# Carbon-S

**English** · [简体中文](README.zh-CN.md)

**A small multimodal model for edge devices** · S0 / 0.9.6 · Single instance · Local execution

Carbon-S pairs a short context window with external memory. Inputs, retrieved passages and generated output share a rolling cache. When space runs out, the prefix stays and the oldest unpinned page goes first.

Try the camera preview or run the cache and training budget simulations. No dedicated GPU or model download is required. The release contains reference specifications and synthetic traces, with no pretrained weights.

[Model card](MODEL_CARD.en.md) · [Benchmarks](BENCHMARK.en.md) · [Known issues](KNOWN_ISSUES.en.md) · [Contributing](CONTRIBUTING.en.md) · [Roadmap](ROADMAP.en.md) · [Changelog](CHANGELOG.en.md) · [Share](SHARE.en.md)

## Quick start

Use Python 3.9+ and a desktop browser. No third-party Python packages are required.

```sh
git clone https://github.com/Rubiadragon/Carbon-S.git
cd Carbon-S
python3 run.py
```

On Windows, use `py -3 run.py`. The launcher opens the [local console](http://127.0.0.1:8765/). The preview opens in English. Use **简体中文** or **English** in the header to switch languages. Select **Enable camera** and allow access, or choose **Camera-free mode**. The preview stays local. It never records, uploads or requests audio. Select **Stop preview** or switch tabs to release the camera. Press Ctrl+C in the terminal to stop the server.

You can also open [web/index.html](web/index.html) from the cloned folder. Use the launcher if the browser restricts file access.

[Vision setup](docs/vision.en.md) · [Technical guide](docs/guide.en.md) · [Chinese PDF](docs/guide.pdf) · [S0 configuration](configs/s0.json)

## S0 reference profile

| Parameter | Default |
| --- | --- |
| Context length | (3.2 × 10¹³) / 10¹² tokens |
| Cache elements | 65,536 FP16 values, including 16,384 pinned |
| Decoder | 8 layers, width 512, GQA with 8 query heads and 2 KV heads |
| KV cache | 1,048,576 bits, including 786,432 rolling bits |
| Retrieval | Top-8, 256 dimensions, 32,768 bits of scratch space |
| Recovery | 512-bit descriptor, external index accounted separately |
| Reasoning | Adaptive budget with a separate submission deadline |

## What you can run

```sh
python3 simulate.py
python3 benchmark.py
python3 -m unittest discover -s tests
```

The [default trace](examples/s0.txt) shows the second decode page evicting `input.0`. Compare three retrieval budgets with the [pressure test](BENCHMARK.en.md). None of these commands uses the camera.

## Multimodal design and example tasks

The design combines visual tracking, sound localization, speech analysis and language understanding. It aligns events across modalities and uses subsequent frames to correct actions. These are test scenarios for the design. The local preview has no recognition, microphone input or game controls.

| Scenario | Input | Expected behavior |
| --- | --- | --- |
| Game control | Minimap, stereo audio and a teammate saying “Left, hold fire” | Turn left while staying in cover. Keep holding fire even after a target appears. |
| Meeting review | Audio, slides and chat | Extract owners and deadlines. Keep “discuss next week” open. |
| Debugging | Error screenshot, patch and reproduction steps | Isolate a change and propose a minimal test. Mark unexecuted tests as pending. |
| Speech coaching | Reference sentence and audio | Flag missing words and misplaced stress. Request another take for masked segments. |
| UI tasks | Instructions, screen and action feedback | Verify a receipt before repeating a submission. |

## Scoring

**No measured model scores are available.** Consider a hypothetical set of 100 responses. Count each once, checking unsupported claims first.

| Metric | Rule | Illustration |
| --- | --- | ---: |
| Task accuracy | Meets every constraint and matches the reference | 82 / 100 = 82% |
| Response-level hallucination | Includes at least one unsupported factual claim | 7 / 100 = 7% |
| Other error | Misses a step, violates a constraint or miscalculates | 11 / 100 = 11% |

Given only footsteps on the left and an instruction to stay still, “Left, count unknown” is correct if the agent stays put. Claiming three targets invents evidence. Moving left despite identifying the direction correctly is a separate execution error.

## Training recipe

1. **SFT** Pack 8 prefix, 16 input and 8 target tokens. Only targets contribute to the loss.
2. **DPO** Prefer verified completion over a bare acknowledgement. Freeze the SFT checkpoint as reference.
3. **Evaluation** Clear the cache at cycles 0, 64 and 512. Score generation and reranking separately.

One simulated epoch accounts for 8,192 tokens, 2,048 supervised targets and 16 updates. Actual training requires a model, dataset and training framework.
