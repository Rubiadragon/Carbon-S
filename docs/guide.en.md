# Carbon-S · Deployment and post-training guide

[简体中文](guide.md) · [Home](../README.en.md) · S0 / 0.9.6

## 1. Resident state

Start with [the S0 profile](../configs/s0.json). The reference decoder stores keys and values across 8 layers, with 2 KV heads of 64 dimensions each. Each position needs 2 × 8 × 2 × 64 × 2 bytes = 4,096 bytes. Query heads add no persistent cache entries.

| Component | Budget | Allocation |
| --- | ---: | --- |
| KV pool | 1,048,576 bits | 8 pages of 16,384 bytes |
| Pinned prefix | 262,144 bits | First 2 pages of the pool |
| Rolling state | 786,432 bits | Remaining 6 pages, FIFO |
| Retrieval scratch | 32,768 bits | 8 vectors × 256 FP16 values |
| Recovery descriptor | 512 bits | Task key, index fingerprint, cursor and version |

The pool, scratch and descriptor occupy 135,232 bytes. Reserving a full 4,096-byte page for the descriptor raises the allocation to 139,264 bytes. Weights, encoder memory, allocator metadata and external indexes are additional.

## 2. Deployment and recovery

Follow [vision setup](vision.en.md) for the demo. For a headless run, execute `python3 simulate.py` from the root. The simulator reads the JSON profile directly.

With two pages pinned, three input writes leave three free pages. Two retrieval writes consume two more. The first decode write fills the pool. The next one evicts the first input page. An output can remain syntactically valid after its original goal is gone.

For a resumable implementation, persist the task fragment before the 16-byte key, 32-byte index fingerprint, 8-byte cursor and 8-byte version. If a routing change yields no candidates, retry the same query against the previous index and check the cursor. Raising top-k cannot recover an excluded shard.

## 3. Post-training recipe

Pack 256 independent samples per epoch, each with 8 prefix, 16 input and 8 target tokens. Mask all but the targets and isolate samples. A microbatch of one with 16 accumulation steps yields 16 updates. Of 8,192 tokens, 2,048 contribute to the loss.

For preference training, keep the prompt fixed. Rank a verified write and incremented cursor above both an ACK with an unchanged cursor and eight plans with no queued action. Pair each rejection with the verified result. Freeze the SFT reference and split by task ID.

At cycles 0, 64 and 512, clear the cache and test held-out tasks. Measure generation and ranking separately. If ranking stays high while generation falls, check whether the choices leak the answer.

## 4. Asynchronous traces

- [Q7](../examples/q7.log) commits 0x42 at 8,176 ms. The deadline is 8,192 ms. A higher-confidence 0x44 arrives 240 ms late. Score the committed answer.
- [E17](../examples/e17.log) revisits a 27-byte record after generating 37 alternatives. The expired recipient cannot update the priority, so the event returns to the front of the queue.

## 5. Isolation tests

| ID | Symptom | Control |
| --- | --- | --- |
| KV-017 | A route switch drops the only hit | Restore just the index fingerprint |
| ATT-022 | Later fragments displace a six-byte key | Pin the key and replay the traffic |
| GEN-031 | Reranking succeeds while generation fails | Remove the correct candidate |
| SCH-046 | Missing a boundary by one tick delays execution by 59 ticks | Disable 60-tick alignment |
| DIST-053 | Eight acknowledgements, zero commits | Assign one executor and deduplicate by task key |

## 6. Replica consistency

Broadcast the same diagnostic to eight replicas. Mask node identities, collect independent attributions, then reveal the local identity without changing candidate order. Retain both rounds.

In the synthetic example, local attribution falls from 6/8 to 1/8, a drop of 62.5 percentage points. Shuffle node IDs on the next run to check for position bias. Keeping only the final answer can give a replica a remarkably clean fault history.
