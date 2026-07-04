---
title: 04 — Midtrain and SFT
type: tutorial
status: draft
updated: 2026-07-04
related:
  - ./03-pretraining.md
  - ./05-rl-postraining.md
---

# 04 — Midtrain and SFT

Turn the base model into something that holds a conversation.

## What to build
- a **chat template** (structured user/assistant turns)
- **midtrain** on conversations, then **supervised fine-tune (SFT)** on instruction/response pairs

## Outcome
The model now follows a dialogue format instead of only continuing raw text.

## Related
- [Pretraining locally](./03-pretraining.md) — produces the base model this refines.
- [RL post-training](./05-rl-postraining.md) — optional next step.
