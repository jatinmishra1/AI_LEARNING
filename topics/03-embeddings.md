# 03 — How Machines Represent Meaning (Vectorization & Embeddings)

Course section: third topic (course named vectorization + embeddings; ideas sequenced by mentor) · Date: 2026-12-20

## 1. Core mental model
A token ID is a roll number: it says WHICH token, not what it means. To capture meaning,
give each item GPS coordinates for meaning: a vector (list of numbers) where similar
meanings land near each other. Embeddings are such vectors, LEARNED from how words are used.

## 2. Why it exists / what came before
| Method | How | Problem |
|---|---|---|
| Token IDs | one number per token (cat 9059, kitten 114502) | no meaning: by ID, truck is "closer" to cat than kitten |
| One-hot | vocab-length list, all 0 except one 1 | every word equally different; 2 lakh numbers, 1,99,999 zeros |
| Bag of words | count each vocab word in a sentence | order lost (dog bites man = man bites dog); "automobile" ≠ "car" (like Postgres tsvector) |
| **Embeddings** | short learned list, e.g. 300 (word2vec) / 1,536 (text-embedding-3-small) | captures meaning, compact |

## 3. Internal execution flow
**Learning (done once by the model maker):** "you know a word by the company it keeps".
Start every word at random numbers → read huge text → words with similar surroundings get
nudged closer, others apart → repeat billions of times → similar words end up near each other.

**Semantic search (what YOU build):**
```mermaid
flowchart LR
  subgraph ONCE
    D[documents] --> C[cut into chunks] --> E1[embedding model] --> V[(table: id, text, vector)]
  end
  subgraph EVERY SEARCH
    Q[query] --> E2[SAME embedding model] --> QV[query vector]
    QV --> S[cosine vs stored vectors] --> T[top results]
  end
  V --> S
```
**TRAINING ≠ EMBEDDING.** Training = how the model was built (maker, once). Embedding = using it:
text in → vector out, like calling a function or running a SELECT. You never "train" on your articles to search them.

## 4. Key formulas & numbers
- cosine(A,B) = (A·B) / (|A|×|B|); A·B = multiply matching positions and add; |A| = √(sum of squares).
  1 = same direction (similar) · 0 = right angle (unrelated) · −1 = opposite.
  [1,0]/[0,1] → 0 · [1,2]/[2,4] → 1 (length ignored) · cat[4,1]/kitten[2,0.5] → 1.0, but by distance dog is nearer.
- Storage: dimensions × 4 bytes × count. 1,536 → 6 KB/vector → 10 lakh ≈ 6 GB. 768 × 4 × 20 lakh ≈ 6.1 GB.
- Dimensions (vector length) ≠ tokens (text length): any text length → same fixed vector length.
- Embedding model input limit: 8,191 tokens (OpenAI text-embedding-3) → long docs must be chunked.
- king − man + woman ≈ queen; Paris − France + Italy ≈ Rome (approximate, nearest word).

## 5. Implementation pattern
Chunk → embed with one model → store vectors (e.g. Postgres + pgvector) → embed query with the
same model → cosine → top-k. Parked exercise: `code/03-embeddings/cosine.py` once I learn Python.

## 6. Connections
- Topic 01: IDs are roll numbers; tokenizer must match model ↔ embedding model must match for docs and query.
- Topic 02: embedding model has its own input limit, like a context window → chunking.
- DB: semantic search index = building an index; model change = full re-index, done blue-green
  (new index in parallel, switch, drop old). Keyword search = tsvector; hybrid = both.

## 7. Misconceptions & traps
- Changing embedding model → RE-EMBED all documents; nothing gets trained.
- Docs from model A + query from model B → garbage with NO error (same vector length, different maps).
- Cosine prefers direction because length changes for reasons unrelated to meaning — not because of "more dimensions"; vectors from one model always have the same dimensions.
- One vector for a 200-page manual = blurry average, and it exceeds the input limit.
- Embeddings are weak at negation ("good" vs "not good"), exact numbers (₹500 vs ₹5,000), private jargon.
- Exact IDs (ORD-48213) need keyword search → hybrid search.
- Embeddings absorb stereotypes from their training text (man:programmer, woman:homemaker study, 2016).

## 8. Interview-critical takeaways
- Why not token IDs / one-hot for meaning; what an embedding is; how it's learned (context).
- Cosine: values, why direction; implement cosine_similarity in code (common coding question).
- Design semantic search: two phases, chunking, same model, hybrid, storage cost, re-embedding on model change.
- Debug "garbage results, no errors after model upgrade" → mixed models → re-embed (or roll back query model until done).

## 9. Where I struggled
- Confused TRAINING with EMBEDDING twice (Q5, Q6) right after it was corrected — top revision item.
- Leaves calculations unfinished (1+2+3+4; storage) and gives diagnosis without the fix (Q6).
- Mixed up tokens and vector dimensions ("768 tokens").
- Copy-pasted an answer once instead of recalling.
- Doesn't know Python yet — skipped the cosine coding task.
- Strong: own-words explanations of context learning, IDs vs meaning, cosine values, chunking reasons.
