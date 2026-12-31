# Contributing samples and evaluations

[Home](README.en.md) · [简体中文](CONTRIBUTING.md)

Pull requests in English or Chinese are welcome. Collaborative training starts with shared examples. This repository runs no central data collector or weight update service.

## Submit a preference pair

Add a JSON file under `examples/`. Pair a verified result with a plausible mistake. Keep every candidate for a task ID in the same split.

```json
{"task_id":"submit-01","input":"ACK only","chosen":"pending","rejected":"completed","split":"eval"}
```

Use synthetic inputs. Leave out camera frames, recordings, credentials and private chats. Include before-and-after output for configuration changes. Update both languages for UI changes.

## Checks

```sh
python3 -m unittest discover -s tests
python3 benchmark.py
node tests/preview.cjs
```

Only the preview test needs Node.js. It uses a mock camera.
