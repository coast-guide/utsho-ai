---
title: Model artifact vs runtime
type: explanation
status: stable
updated: 2026-07-04
related:
  - ./how-llms-are-built-and-shipped.md
  - ./safetensors-vs-gguf.md
  - ./inference-engines.md
---

# Model artifact vs runtime

The core conceptual split. In SaaS, the **container is the unit of portability** — code + deps + runtime in
one image, pushed to a registry, pulled anywhere. In LLMs the deliverable is **data (trained weights)**, so
portability separates into two things that are chosen and shipped independently: the **artifact** and the
**runtime**.

## The artifact is a directory of files, not a container

A shipped model is:

- **Weights** in [`safetensors`](./safetensors-vs-gguf.md) (its properties live in that note).
- **`config.json`** — architecture hyperparameters (layers, heads, dims, vocab).
- **Tokenizer files** — vocab/merges to turn text into token IDs.
- **Model card** — README with eval numbers, license, intended use, limitations.

That directory is **platform-agnostic by construction**: just tensors + metadata. The runtime is chosen
separately, based on *where* it's deployed.

## The SaaS analogy, corrected

Docker and K8s are still present — but around the **serving process**, not the model. The model is the
payload the container loads (often pulled from Hugging Face Hub at startup, or baked into the image).

| Layer | SaaS analog | LLM reality (2026) |
|---|---|---|
| **Artifact format** | Docker image | [`safetensors`](./safetensors-vs-gguf.md) (GPU) or `GGUF` (local/CPU) |
| **Registry** | Docker Hub / ECR | **Hugging Face Hub** — git + git-LFS; you literally `git push` weights |
| **Runtime / engine** | container runtime (containerd) | [inference engine](./inference-engines.md): vLLM / SGLang / llama.cpp |
| **Orchestration** | Kubernetes | Kubernetes still — it orchestrates the **inference server**, not the model |

So "pull from a repo, run anywhere" becomes: **`safetensors` (or `GGUF`) pulled from Hugging Face Hub, loaded
by an inference engine, wrapped in an OCI image, scaled by Kubernetes.** Docker/K8s are one layer out from
where a SaaS engineer expects them.

## Related
- [safetensors vs GGUF](./safetensors-vs-gguf.md) — the artifact formats in depth.
- [Inference engines](./inference-engines.md) — the runtimes in depth.
- [Ship it](../tutorials/06-ship-it.md) — building this artifact + runtime by hand.
