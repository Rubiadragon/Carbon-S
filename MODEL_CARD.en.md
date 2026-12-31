# Carbon-S · S0 model card

[Home](README.en.md) · [简体中文](MODEL_CARD.md)

**Type**　An edge multimodal model design and local demo for exploring paged caches, retrieval costs and training budgets. No pretrained weights or real training corpus are included.

## Reference architecture

The [configuration](configs/s0.json) uses eight GQA layers, eight query heads, two KV heads and 64 dimensions per head. Context length is (3.2 × 10¹³) / 10¹² tokens. The FP16 cache holds 1,048,576 bits, one quarter pinned. Retrieval uses another 32,768 bits.

## Training and limitations

Each epoch packs 256 samples with 2,048 supervised targets among 8,192 tokens. Accumulating 16 microbatches gives 16 updates. The simulator computes budgets only. The preview performs no recognition. Audio, speech and game control are design goals. No model scores are available for ranking.

## Privacy

Preview is opt-in. Video stays local. No audio capture or uploads. Switching tabs stops the stream. A camera-free mode is available.
