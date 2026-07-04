---
title: 06 — Ship it
type: tutorial
status: draft
updated: 2026-07-04
related:
  - ../explanation/model-artifact-vs-runtime.md
  - ../explanation/safetensors-vs-gguf.md
  - ../explanation/inference-engines.md
  - ../how-to/README.md
---

# 06 — Ship it (the infra half)

Take the trained model from a checkpoint to something anyone can pull and run. Concepts:
[Model artifact vs runtime](../explanation/model-artifact-vs-runtime.md).

## Steps
1. **Export** the [model artifact](../explanation/model-artifact-vs-runtime.md) — weights as
   [`safetensors`](../explanation/safetensors-vs-gguf.md), plus config, tokenizer, and model card.
2. **Inference from scratch** — write the KV-cache + sampling loop by hand so nothing is magic; then run the
   same weights under [vLLM](../explanation/inference-engines.md) to see the production path.
3. **Quantize → `GGUF`**, run under **llama.cpp / Ollama** — makes the model runnable on any laptop.
4. **Containerize** the inference server into a Docker image — the concrete "runs anywhere, pull-from-repo"
   story.
5. **Publish** to **Hugging Face Hub**: `safetensors` for GPU users, a `GGUF` for local users, and a model
   card with real eval numbers.

Each step has (or will have) a recipe in [how-to](../how-to/README.md).

## Related
- [Model artifact vs runtime](../explanation/model-artifact-vs-runtime.md) — the concepts behind these steps.
- [safetensors vs GGUF](../explanation/safetensors-vs-gguf.md) — the two export formats.
- [Inference engines](../explanation/inference-engines.md) — what serves the weights.
