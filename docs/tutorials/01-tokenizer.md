---
title: 01 — Tokenizer from scratch
type: tutorial
status: draft
updated: 2026-07-04
related:
  - ./00-decisions-and-scope.md
  - ./02-transformer.md
  - ../reference/glossary.md
---

# 01 — Tokenizer from scratch

Implement byte-level **BPE** (Byte-Pair Encoding) by hand: train merges on a text sample, then `encode` /
`decode`.

## What to build
- A trainer that starts from raw bytes and iteratively merges the most frequent adjacent pair, building a
  vocab of merges.
- `encode(text) -> [int]` and `decode([int]) -> text`, exact round-trip.

## What to understand
- **Why byte-level:** no out-of-vocabulary tokens, language-agnostic, and a fixed 256-symbol base alphabet.
- The **vocab-size vs merge-count** tradeoff: bigger vocab → shorter sequences but a larger embedding table.

## Validation (the oracle)
Identical `encode`/`decode` output vs. `tiktoken` / the nanochat tokenizer on the same input string.

## Related
- [Decisions & scope](./00-decisions-and-scope.md) — why hand-written.
- [The Transformer by hand](./02-transformer.md) — consumes these token IDs.
- [Glossary](../reference/glossary.md) — BPE, vocab, token.
