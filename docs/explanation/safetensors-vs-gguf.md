---
title: safetensors vs GGUF
type: explanation
status: stable
updated: 2026-07-04
related:
  - ./model-artifact-vs-runtime.md
  - ./inference-engines.md
  - ../how-to/README.md
---

# safetensors vs GGUF

The two weight formats that matter in 2026. The rule is **route by format, don't convert everything**: a
model is trained and stored in `safetensors`, then *either* served on GPU directly from `safetensors`, *or*
converted to `GGUF` for portable local/CPU inference. See [Sources](../reference/sources.md#formats).

| | **safetensors** | **GGUF** (GGML Unified Format) |
|---|---|---|
| **Role** | training, distribution, **direct GPU serving** | **quantized local/CPU inference** |
| **Used by** | vLLM, SGLang, HF Transformers (incl. LoRA adapters) | llama.cpp, Ollama, LM Studio |
| **Layout** | tensors + metadata; memory-mapped, zero-copy load | single self-contained file, all metadata bundled |
| **Quantization** | full-precision source of truth (quantize downstream) | built-in (Q2…Q8 and k-quant variants) |
| **Safety** | **cannot execute code on load** (unlike pickle/`.bin`) | data-only container |

`safetensors` is the **source of truth** — the HuggingFace-standard format for training, storage, and
distribution, and what GPU [inference engines](./inference-engines.md) load directly. It replaced the legacy
PyTorch `pickle`/`.bin` format specifically because pickle can execute arbitrary code on load.

`GGUF` is the **portability format** — self-contained and quantized, it's what makes a model runnable on an
arbitrary laptop or CPU.

## Related
- [Model artifact vs runtime](./model-artifact-vs-runtime.md) — why format choice is separate from runtime.
- [Inference engines](./inference-engines.md) — which engine consumes which format.
- [Ship it](../tutorials/06-ship-it.md) — exporting to safetensors then converting to GGUF, by hand.
