---
title: How LLMs are built and shipped
type: explanation
status: stable
updated: 2026-07-04
related:
  - ./model-artifact-vs-runtime.md
  - ./safetensors-vs-gguf.md
  - ./inference-engines.md
  - ./training-stack.md
  - ../tutorials/00-decisions-and-scope.md
---

# How LLMs are built and shipped

The mental model this whole project is organized around. The single most important idea — and where LLMs
differ from traditional SaaS — is that **the deliverable is data (trained weights), not code**. Portability
therefore splits into two independent halves: the *artifact* and the *runtime*. This note is the overview;
each linked note goes deep on one piece.

## The lifecycle

```
data curation → tokenizer → pretrain → midtrain → SFT → preference/RL (GRPO/DPO)
              → eval → quantize/export → serve → monitor
```

Karpathy's **nanochat** is deliberately a miniature of exactly this spine (Rust tokenizer → pretrain on
FineWeb → midtrain on conversations → SFT → optional GRPO on GSM8K → web UI). That, with **nanoGPT**, is the
reference implementation and correctness oracle used across the [tutorials](../tutorials/README.md): read it,
but write every core component yourself and diff behavior against it. See [Sources](../reference/sources.md#reference-implementations).

## The two halves (read these next)

1. **[Model artifact vs runtime](./model-artifact-vs-runtime.md)** — a shipped model is a *directory of
   files*, not a container; the runtime that serves it is chosen separately. This note also carries the
   corrected SaaS→LLM analogy table (where Docker/K8s actually live).
2. **[safetensors vs GGUF](./safetensors-vs-gguf.md)** — the two artifact formats and the "route by format,
   don't convert everything" rule.
3. **[Inference engines](./inference-engines.md)** — vLLM / SGLang / llama.cpp: what actually runs the
   weights.
4. **[The training stack](./training-stack.md)** — how the weights are made above toy scale.

## Scale reality (why this project keeps the model small)

- **nanochat** (full ChatGPT-style pipeline from scratch): ~$100, ~4 hours on an **8×H100** node.
- **nanoGPT single-GPU speedrun** (GPT-2 124M): ~90 minutes on a **4090 (24 GB)**.
- **modded-nanogpt speedrun** (3.28 val loss on FineWeb): sub-90-second training on **8×H100**, ~30× over
  baseline — via a **Muon** optimizer, FlexAttention, value embeddings, and U-Net skip connections.

A single small consumer laptop GPU is well below a 4090, so the discipline is: **build and debug the whole
pipeline locally on a small model**; the identical code could later target a rented multi-GPU node by config
change only. That local-dev / cloud-run split *is* the production workflow. See
[Decisions & scope](../tutorials/00-decisions-and-scope.md) and [Sources](../reference/sources.md#scale).

## Related
- [Model artifact vs runtime](./model-artifact-vs-runtime.md) — the core split, in depth.
- [Ship it](../tutorials/06-ship-it.md) — where this lifecycle's tail is executed by hand.
- [Decisions & scope](../tutorials/00-decisions-and-scope.md) — the choices that pin this project's scale.
