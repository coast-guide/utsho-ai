---
title: Utsho Wiki — Home
type: reference
status: stable
updated: 2026-07-04
related:
  - ./_meta/editing-guide.md
---

# Utsho Wiki

The living knowledge base for **building a small LLM from scratch, locally, with nothing abstracted** in the
core components — then publishing it. This page is the root **Map of Content (MOC)**: the router to every
other note.

New here? Read [How LLMs are built and shipped](./explanation/how-llms-are-built-and-shipped.md) for the
mental model, then follow the [tutorials](./tutorials/README.md) in order.

## How this wiki is organized

Notes are **atomic** (one idea each) and grouped by *reader intent* using the Diátaxis model. Each section's
`README.md` is its own MOC. Editors: start at the **[Editing Guide](./_meta/editing-guide.md)**.

| Section | Reader intent | Enter via |
|---|---|---|
| **[Explanation](./explanation/README.md)** | Understand the *why* / theory | study, away from keyboard |
| **[Tutorials](./tutorials/README.md)** | Learn by building, start to finish | the guided path, in order |
| **[How-to](./how-to/README.md)** | Accomplish one specific task | you already know the basics |
| **[Reference](./reference/README.md)** | Look up a fact | quick lookup mid-work |

## The build path at a glance

1. [Decisions & scope](./tutorials/00-decisions-and-scope.md)
2. [Tokenizer](./tutorials/01-tokenizer.md) →
3. [Transformer](./tutorials/02-transformer.md) →
4. [Pretraining](./tutorials/03-pretraining.md) →
5. [Midtrain & SFT](./tutorials/04-midtrain-and-sft.md) →
6. [RL post-training](./tutorials/05-rl-postraining.md) (optional) →
7. [Ship it](./tutorials/06-ship-it.md)

## Meta
- [Editing Guide](./_meta/editing-guide.md) — the rules (read before editing).
- [Note Template](./_meta/note-template.md) — copy to start a note.
- [Sources](./reference/sources.md) — cited, dated evidence for every stale-able claim.
- [`llms.txt`](../llms.txt) — machine-readable map for AI agents (repo root).
