# 01 — Tokenization

Course section: first topic · Date: 2026-12-19

## 1. Core mental model
A model is a giant calculator: it only takes numbers. The tokenizer is a separate,
frozen program that cuts text into pieces (tokens) and looks up each piece's number
(token ID) in its list (vocabulary). The model only ever sees and returns token IDs.

## 2. Why it exists — how big should a piece be?
| Piece | List size | Problem |
|---|---|---|
| Letter | ~100 | far too many pieces → model work explodes (every piece compared with every other: 10× pieces ≈ 100× work); a letter has no meaning |
| Whole word | millions | huge memory; new words/names/typos → one shared `UNKNOWN` ID, meaning lost |
| **Subword** (GPT) | 50k–200k | common words whole, rare words from parts, nothing ever unknown |

Cheap step = tokenizer (cut + look up). Expensive step = model (thinking about the pieces).

## 3. Internal execution flow
```mermaid
flowchart TD
  T["text: Hi there!"] --> C["1. chunk the TEXT: Hi | ␣there | !  (space sticks to next word)"]
  C --> B["2. UTF-8 table: chunk → bytes 0–255  e.g. Hi → 72,105"]
  B --> G["3. BPE: glue pairs inside each chunk, earliest-learned rule first"]
  G --> L["4. GPT's token list: piece → token ID  Hi→12194 ␣there→1354 !→0"]
  L --> S["5. app adds special tokens: <|start|>user<|message|> … <|end|>"]
  S --> M["MODEL (IDs in → IDs out)"]
  M --> D["decode: IDs → bytes → join → text"]
```
Two different tables: **UTF-8** (character → bytes, same on every computer) vs
**token list** (piece → ID, specific to one tokenizer). `!` = byte 33 but token 0.

**BPE training (once, by counting):** start with 256 bytes → count every neighbouring
pair (weighted by word frequency) → glue the most frequent → repeat until list size reached.
Output = list + ordered glue rules.
**BPE encoding (every message, no counting):** split into bytes → repeatedly apply the
earliest-learned rule that fits (not left-to-right) → stop when none fits → look up IDs.
Toy: rules c+a, ca+t, ca+n, b+a → `cans`=[can][s], `tab`=[t][a][b] (order in a pair matters),
`bacat`=[ba][cat].

## 4. Key numbers
- `r50k_base` 50,257 = 256 bytes + 50,000 glues + 1 special.
- fertility = tokens ÷ words. "I love you": English 3/3 = 1.0; Hindi on cl100k 24/5 = 4.8, on o200k 6/5 = 1.2.

## 5. Implementation
`tiktoken` (OpenAI). Step-by-step tool: `code/01-tokenization/dry_run.py "any text"`.
Visual: tiktokenizer.vercel.app (turn on "Show whitespace").

## 6. Connections
- Vocabulary = dimension table / dictionary encoding: piece ↔ surrogate key.
- Tokenizer and model must match, like a fact table and its dimension table:
  `␣love` = 3021 in cl100k but 3047 in o200k.
- Special tokens = an ETL delimiter guaranteed never to appear in the data.
- Versions: r50k (GPT-2/3) → p50k (Codex; space-run pieces) → cl100k (GPT-3.5/4; numbers in ≤3 digits)
  → o200k (GPT-4o, 4.1, o1/o3, GPT-5; better non-English) → o200k_harmony (gpt-oss).
- Other methods: WordPiece (BERT; glue pairs that appear together more than by chance; `##ing`),
  Unigram (T5; start huge and REMOVE least useful). SentencePiece = Google tool, space shown as `▁`.

## 7. Misconceptions & traps
- One character ≠ one token: `é`, `म`, 😀 can be 1–4 tokens; no glue rule → stays as separate bytes.
- Splitting into bytes loses no information; decode joins the bytes back.
- `Hello`, `␣Hello`, `hello`, `HELLO` are all different tokens.
- Chunking happens on text BEFORE bytes; glues never cross chunks (no `dog.` `dog!` tokens).
- Typed text `<|end|>` becomes ordinary tokens, never the real special ID. That stops faking
  markers, but not plain-text "ignore all rules" prompt injection.
- Bigger list → fewer tokens (benefit) but more model memory and rarer, less-learned pieces (cost).

## 8. Interview-critical takeaways
- Explain BPE training + encoding in 3–4 sentences.
- Why non-English costs more: rare in tokenizer training → few glues → high fertility →
  more cost (billed per token), slower (one token generated at a time), less fits (context), worse quality.
- Count tokens with the model's own tokenizer, or your cost and limit checks are wrong.

## 9. Where I struggled
- First lesson was too dense; I needed basics (numbers-only, two tables) built step by step.
- Mixed up byte values and token IDs; thought bytes came before chunking (fixed).
- Thought an unglued `é` would "eventually" become one token (fixed with the `tab` analogy).
- Special tokens: gets the core, but couldn't explain why plain-text markers fail (CSV analogy) — twice.
- Tends to give the thing, not the cause/effect: "results deviate", "large range of words", fix missing in Q4.
- Missed the side effect of space-attached tokens (same word → several IDs).
- Unigram vs BPE: didn't know.
