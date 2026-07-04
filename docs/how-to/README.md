---
title: How-to — MOC
type: reference
status: stable
updated: 2026-07-04
related:
  - ../README.md
  - ../tutorials/06-ship-it.md
---

# How-to (task recipes)

Task-oriented recipes for someone who already knows the basics and needs to get one specific thing done.
Distinct from [tutorials](../tutorials/README.md) (guided learning) — these are terse, goal-first.

## Recipes
_None written yet._ Planned, to be filled as the [Ship it](../tutorials/06-ship-it.md) phase is executed
(create each as its own note per the [editing guide](../_meta/editing-guide.md)):

- `export-to-safetensors.md` — save a checkpoint as `safetensors` + `config.json` + tokenizer.
- `quantize-to-gguf.md` — convert `safetensors` → `GGUF` and run under llama.cpp/Ollama.
- `serve-with-vllm.md` — serve the model with vLLM.
- `containerize-the-server.md` — build an OCI image around the inference server.
- `publish-to-hf-hub.md` — push weights + model card to Hugging Face Hub.

> When you write one, add it above and, if central, to [`llms.txt`](../../llms.txt).
