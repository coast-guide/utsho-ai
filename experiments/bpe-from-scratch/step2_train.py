"""Step 2 — The BPE training loop.

"Training" a BPE tokenizer has NOTHING to do with neural networks or gradient
descent. It is just two operations repeated:

  1. COUNT every adjacent pair of tokens in the text.
  2. MERGE the single most frequent pair into a brand-new token, everywhere.

Repeat N times. Each merge is a rule "(a, b) -> new_id". The ordered list of
those rules IS the trained tokenizer. That's it — deterministic, no learning
rate, no randomness.

Why the *most frequent* pair? Merging the commonest pair removes the most
tokens per step, i.e. it shrinks the sequence the most. BPE literally began as
a 1994 data-compression algorithm (Philip Gage); we've repurposed compression
to discover useful subword tokens.

Run:  uv run python step2_train.py
"""

# A small training corpus. Lots of natural repetition (the, token, common,
# pair, merge, spaces) so the merges are easy to see with only ~20 of them.
corpus = (
    "A tokenizer turns text into tokens, and tokens into ids. "
    "The tokenizer learns which byte pairs are common, then merges the most "
    "common pair again and again. Common pairs become single tokens, so common "
    "text becomes shorter. The more common a pair, the sooner it is merged. "
    "This is byte pair encoding: count the pairs, merge the top pair, repeat."
)

NUM_MERGES = 20


def get_pair_counts(ids):
    """Count how often each adjacent pair (ids[i], ids[i+1]) occurs."""
    counts = {}
    for pair in zip(ids, ids[1:]):          # (a,b) for every neighbouring pair
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def merge(ids, pair, new_id):
    """Return a new list where every occurrence of `pair` is replaced by new_id."""
    out, i = [], 0
    while i < len(ids):
        if i < len(ids) - 1 and (ids[i], ids[i + 1]) == pair:
            out.append(new_id)              # collapse the two tokens into one
            i += 2
        else:
            out.append(ids[i])
            i += 1
    return out


# --- start from raw bytes (Step 1) ---
ids = list(corpus.encode("utf-8"))
original_len = len(ids)

# vocab maps every token id -> the exact bytes it expands to.
# Base: the 256 single bytes. Each merge adds one entry.
vocab = {i: bytes([i]) for i in range(256)}
merges = {}                                 # (a, b) -> new_id, in learned order


def show(i):
    """Render a token id as the text it stands for (for readable output)."""
    return vocab[i].decode("utf-8", errors="replace")


print(f"corpus: {len(corpus)} chars -> {original_len} byte tokens\n")
print(f"training {NUM_MERGES} merges (watch the most frequent pair win each round):\n")

for k in range(NUM_MERGES):
    counts = get_pair_counts(ids)
    if not counts:
        break
    top_pair = max(counts, key=counts.get)  # the single most frequent adjacent pair
    freq = counts[top_pair]
    new_id = 256 + k                         # next fresh id, above the 256 bytes
    merges[top_pair] = new_id
    vocab[new_id] = vocab[top_pair[0]] + vocab[top_pair[1]]
    ids = merge(ids, top_pair, new_id)       # apply it to shrink the sequence
    print(
        f"  merge {k + 1:>2}: {show(top_pair[0])!r} + {show(top_pair[1])!r} "
        f"(x{freq})  ->  id {new_id} = {show(new_id)!r}"
    )

print()
print(f"vocabulary size : 256 base + {len(merges)} merges = {256 + len(merges)}")
print(f"sequence length : {original_len} -> {len(ids)}  ({original_len / len(ids):.2f}x shorter)")
print("\nthe learned tokens (new id -> the text it now represents as ONE token):")
for pair, new_id in merges.items():
    print(f"  {new_id} = {show(new_id)!r}")
