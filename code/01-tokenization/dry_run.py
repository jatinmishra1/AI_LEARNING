r"""Dry run of GPT-4o's real tokenizer (o200k_base), one step at a time.

Mentor-provided exploration tool, not your exercise. Change TEXT and run:
    .\.venv\Scripts\python code\01-tokenization\dry_run.py
or pass your own sentence:
    .\.venv\Scripts\python code\01-tokenization\dry_run.py "I love pizza"
"""
import sys

import regex  # installed together with tiktoken
import tiktoken

sys.stdout.reconfigure(encoding="utf-8")

TEXT = sys.argv[1] if len(sys.argv) > 1 else "Hi there!"

enc = tiktoken.get_encoding("o200k_base")
ranks = enc._mergeable_ranks  # piece (bytes) -> rank; in tiktoken the rank IS the token ID


def show(pieces):
    return " ".join(f"[{p.decode('utf-8', errors='replace')!s}]".replace(" ", "␣") for p in pieces)


print(f'INPUT TEXT: "{TEXT}"\n')

# STEP 1: clean-up. GPT's tokenizer does none.
print("STEP 1  CLEAN-UP: none for GPT, text stays exactly as typed\n")

# STEP 2: cut into chunks with the tokenizer's own regex pattern.
chunks = regex.findall(enc._pat_str, TEXT)
print("STEP 2  CUT INTO CHUNKS:", "  ".join(f'"{c}"' for c in chunks), "\n")

all_ids = []
for chunk in chunks:
    # STEP 3: chunk -> UTF-8 bytes; each byte starts as its own piece.
    raw = chunk.encode("utf-8")
    pieces = [bytes([b]) for b in raw]
    print(f'--- chunk "{chunk}" ---')
    print(f"STEP 3  BYTES: {list(raw)}")
    print(f"        start pieces: {show(pieces)}")

    # STEP 4: apply glue rules. Each round: among all neighbouring pairs, glue the one
    # whose combined piece has the SMALLEST rank (= learned earliest). Stop when no pair is in the list.
    step = 1
    while True:
        best = None
        for i in range(len(pieces) - 1):
            r = ranks.get(pieces[i] + pieces[i + 1])
            if r is not None and (best is None or r < best[0]):
                best = (r, i)
        if best is None:
            print("        no glue rule fits any pair -> STOP")
            break
        r, i = best
        a, b = pieces[i], pieces[i + 1]
        pieces = pieces[:i] + [a + b] + pieces[i + 2:]
        print(f"STEP 4.{step} glue {show([a])}+{show([b])} (rule #{r}) -> {show(pieces)}")
        step += 1

    # STEP 5: look up each final piece's number.
    ids = [ranks[p] for p in pieces]
    print(f"STEP 5  LOOK UP NUMBERS: {show(pieces)} -> {ids}\n")
    all_ids += ids

assert all_ids == enc.encode(TEXT), "dry run disagrees with tiktoken"
print(f"TEXT IDS (matches tiktoken): {all_ids}\n")

# STEP 6: special pieces, using gpt-oss's published chat format (o200k_harmony).
h = tiktoken.get_encoding("o200k_harmony")
wrapped = f"<|start|>user<|message|>{TEXT}<|end|><|start|>assistant"
final = h.encode(wrapped, allowed_special="all")
print("STEP 6  ADD SPECIAL PIECES (gpt-oss chat format):")
print(f"        {wrapped}")
print(f"        -> {final}")
print("        pieces:", " ".join(f"[{h.decode([t])}]".replace(" ", "␣") for t in final))
print(f"        your text = {len(all_ids)} tokens, model receives {len(final)} tokens\n")

# DECODE: the way back.
out = enc.decode_bytes(all_ids)
print("DECODE  numbers -> bytes:", list(out))
print(f'        bytes -> text: "{out.decode("utf-8")}"')
