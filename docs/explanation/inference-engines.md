---
title: Inference engines (2026 landscape)
type: explanation
status: stable
updated: 2026-07-04
related:
  - ./model-artifact-vs-runtime.md
  - ./safetensors-vs-gguf.md
---

# Inference engines (2026 landscape)

What actually runs the weights. The field consolidated in 2026: **Hugging Face's TGI entered maintenance mode
in March 2026** and now redirects new users to vLLM, SGLang, llama.cpp, and MLX. Hugging Face Inference
Endpoints now **default to vLLM, with SGLang as the alternative**. See [Sources](../reference/sources.md#serving).

| Engine | Use it for | Key mechanism / note |
|---|---|---|
| **vLLM** | default GPU serving; multi-user production | **PagedAttention**; maximizes GPU utilization/concurrency; least ops overhead |
| **SGLang** | low-latency, shared-prefix workloads | **RadixAttention** caches shared prefixes in a trie; ~29% higher throughput on 7–8B on H100, gap narrows to 3–5% at 70B+ |
| **TensorRT-LLM** | maximum NVIDIA-specific performance | low-level hardware optimization; higher complexity |
| **llama.cpp / Ollama** | local / CPU inference | runs a [`GGUF`](./safetensors-vs-gguf.md) on consumer hardware |

**Default choice:** vLLM for most GPU serving; reach for SGLang when latency or heavy shared-prefix reuse
(multi-turn, shared system prompts) dominates; llama.cpp for anything local.

## Related
- [Model artifact vs runtime](./model-artifact-vs-runtime.md) — the engine is the "runtime" half.
- [safetensors vs GGUF](./safetensors-vs-gguf.md) — which format each engine consumes.
- [Ship it](../tutorials/06-ship-it.md) — writing inference by hand, then running under vLLM/llama.cpp.
