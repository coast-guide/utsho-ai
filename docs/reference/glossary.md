---
title: Glossary
type: reference
status: draft
updated: 2026-07-04
related:
  - ./sources.md
  - ../README.md
---

# Glossary

Terms used across the wiki. One line each; link to the note that explains a term in depth.

| Term | Meaning |
|---|---|
| **BPE** | Byte-Pair Encoding — tokenizer that merges frequent adjacent byte pairs. See [01](../tutorials/01-tokenizer.md). |
| **Token** | An integer ID a tokenizer maps text to/from. |
| **RoPE** | Rotary Positional Embedding — encodes position by rotating query/key vectors. See [02](../tutorials/02-transformer.md). |
| **RMSNorm** | Root-mean-square layer normalization; cheaper variant of LayerNorm. |
| **Attention (causal)** | Mechanism where each token attends only to earlier tokens. |
| **AdamW** | Adam optimizer with decoupled weight decay; the default. |
| **Muon** | Newer optimizer used in nanoGPT speedruns for faster convergence. |
| **bf16** | bfloat16 mixed-precision training format. |
| **Gradient checkpointing** | Recompute activations in the backward pass to trade compute for VRAM. |
| **FSDP2** | Fully-Sharded Data Parallel v2 — shards params/optimizer state across GPUs. See [training stack](../explanation/training-stack.md). |
| **SFT** | Supervised Fine-Tuning on instruction/response pairs. |
| **GRPO** | Group Relative Policy Optimization — an RL post-training method. |
| **safetensors** | Safe, memory-mapped weight format; source of truth. See [note](../explanation/safetensors-vs-gguf.md). |
| **GGUF** | Self-contained quantized format for local/CPU inference. |
| **PagedAttention** | vLLM's KV-cache paging for high GPU utilization. |
| **RadixAttention** | SGLang's trie-based shared-prefix KV reuse. |
| **KV cache** | Cached keys/values from prior tokens to avoid recomputation during generation. |
| **MOC** | Map of Content — an index note that routes to atomic notes on a theme. |
| **Diátaxis** | Four-quadrant doc framework: tutorial / how-to / reference / explanation. |

## Related
- [Sources](./sources.md) — evidence for the tool/format claims above.
