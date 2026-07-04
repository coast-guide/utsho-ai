---
title: The production training stack
type: explanation
status: stable
updated: 2026-07-04
related:
  - ./how-llms-are-built-and-shipped.md
  - ../tutorials/03-pretraining.md
---

# The production training stack

How weights are made above toy scale. Not used directly in this project (which stays
[laptop-small](../tutorials/00-decisions-and-scope.md)), but it is the target that the local training code
mirrors — the same concepts, scaled by configuration. See [Sources](../reference/sources.md#training-stack).

| Framework | Niche |
|---|---|
| **PyTorch + FSDP2** | the common substrate; FSDP2 = current fully-sharded data-parallel |
| **torchtitan** | PyTorch-native production pretraining; FSDP2 by default, adds tensor/pipeline parallelism (1D→3D), distributed checkpointing (DCP), crash-debug (Flight Recorder). Cleanest reference for how a real pretrain is *structured* |
| **Megatron-LM / NVIDIA NeMo** | largest custom-kernel and enterprise runs |
| **DeepSpeed** | memory-efficient distributed training |
| **HF TRL / Axolotl / Unsloth** | the fine-tuning and QLoRA ergonomic end |

The through-line: the hand-written [pretraining loop](../tutorials/03-pretraining.md) in this project uses the
same primitives (sharding-ready model, AdamW/Muon, bf16, checkpointing) that these frameworks industrialize.

## Related
- [How LLMs are built and shipped](./how-llms-are-built-and-shipped.md) — where this fits in the lifecycle.
- [Pretraining locally](../tutorials/03-pretraining.md) — the toy-scale version, written by hand.
