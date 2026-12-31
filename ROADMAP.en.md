# Roadmap

[Home](README.en.md) · [简体中文](ROADMAP.md)

These experiments have no scheduled release date.

- [ ] **Constraint retention** Compare pinned and rolling layouts. Verify that the first instruction survives under pressure.
- [ ] **Replay decay** Reduce priority when feedback never arrives. Use E17 to verify that expired events yield the queue.
- [ ] **Multimodal alignment** Measure matching errors on synthetic audio and video events with known offsets. Start with offline fixtures.
- [ ] **Reward design** Score receipt, execution and verified completion separately. An ACK alone must earn no completion reward.
