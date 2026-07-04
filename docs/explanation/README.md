---
title: Explanation — MOC
type: reference
status: stable
updated: 2026-07-04
related:
  - ../README.md
---

# Explanation (the *why*)

Understanding-oriented notes: theory and mental models, read while studying. For the *how*, see
[tutorials](../tutorials/README.md) and [how-to](../how-to/README.md).

## Notes
- [How LLMs are built and shipped](./how-llms-are-built-and-shipped.md) — the production lifecycle and the
  SaaS→LLM mental model. Overview + sub-MOC for the notes below.
- [Model artifact vs runtime](./model-artifact-vs-runtime.md) — the shipped model is *data* (weights),
  separate from the engine that runs it. The core conceptual split.
- [safetensors vs GGUF](./safetensors-vs-gguf.md) — the two weight formats and when each is used.
- [Inference engines](./inference-engines.md) — vLLM, SGLang, TensorRT-LLM, llama.cpp (2026 landscape).
- [The training stack](./training-stack.md) — PyTorch/FSDP2, torchtitan, Megatron, DeepSpeed.
