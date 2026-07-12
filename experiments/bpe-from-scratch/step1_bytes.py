"""Step 1 — Text is bytes.

Before any BPE, understand the ground floor every modern tokenizer stands on:
text becomes a sequence of BYTES (0..255), and that 256-value alphabet can
represent ANY possible text. That's why GPT-2 onward use "byte-level" BPE and
never need an <unk> ("unknown") token.

Run:  uv run python step1_bytes.py
"""

samples = [
    "hello world",
    "café",          # accented letter -> more bytes than chars
    "🌍 tokens",      # emoji -> 4 bytes on its own
    "2022",          # digits (we'll care about these later)
]

print(f"base alphabet: 256 possible byte values (0..255)\n")

for text in samples:
    ids = list(text.encode("utf-8"))          # str -> raw bytes -> list of ints 0..255
    back = bytes(ids).decode("utf-8")          # ints -> bytes -> str (exact inverse)
    print(f"text        : {text!r}")
    print(f"  chars     : {len(text):>2}   (what a human counts)")
    print(f"  bytes/ids : {len(ids):>2}   {ids}")
    print(f"  roundtrip : {back == text}")
    print()

print(
    "Takeaways:\n"
    "  - Any text -> a sequence of ints in [0,255]. Nothing is ever 'unknown'.\n"
    "  - ASCII = 1 byte/char; 'é' = 2 bytes; '🌍' = 4 bytes. chars != bytes.\n"
    "  - So a 256-token base vocabulary already covers ALL text.\n"
    "  - BPE's whole job (next steps): learn to MERGE common byte pairs into new\n"
    "    tokens (ids >= 256) so sequences get SHORTER, without ever losing coverage."
)
