# Revision Log (Leitner)

Rules: fumbled → due next session · shaky → ~3 days · solid → ~1 week, then ~1 month.
A fumble resets the topic to "next session". Each revisit is harder: define → predict → debug → design.

## Due / schedule
| Topic | Confidence | Last reviewed | Next due | Level reached | Notes on gaps |
|-------|------------|---------------|----------|---------------|---------------|
| Tok: special tokens (why plain-text markers fail) | shaky | 2026-12-20 | 2026-12-23 | define | cold: problem + example solid; missed WHY users can't fake it (typed text → ordinary IDs; only the app inserts special IDs) |
| Tok: Unigram vs BPE | shaky | 2026-12-20 | 2026-12-23 | define | cold: "BPE glues, Unigram removes" — missing most-frequent pair / starts huge, removes least useful |
| Tok: space sticks to next word — side effect | shaky | 2026-12-19 | 2026-12-22 | define | gave reason, missed "same word → several IDs" |
| Tok: fertility → cost/speed + fixing it | shaky | 2026-12-19 | 2026-12-22 | predict | cause chain good; no actual fix proposed |
| Tok: bytes vs token IDs, pipeline order | shaky | 2026-12-19 | 2026-12-22 | predict | was confused; fixed this session; said "info lost mostly" |
| Tok: OpenAI encodings r50k→o200k + trade-off | shaky | 2026-12-19 | 2026-12-22 | define | states the change, not the effect |
| Tok: BPE training + encoding by hand | solid | 2026-12-19 | 2026-12-26 | predict | — |
| CW: definition — input AND output both count | shaky | 2026-12-20 | 2026-12-23 | define | final Q1 vague, never named input + output |
| CW: failure modes — rejected vs reply cut off, reply limit | shaky | 2026-12-20 | 2026-12-23 | predict | named window-full; missed reply limit; thought slowness cuts replies |
| CW: app context design — pinned facts, summary + recent, retrieval, cost | shaky | 2026-12-20 | 2026-12-23 | design | fixes = "summarize / ask again"; pinned facts missed; cost reason missed twice |
| CW: stateless model, full history re-sent each turn | solid | 2026-12-20 | 2026-12-27 | predict | — |
| CW: why the window is limited (work ~square, memory, practice) | solid | 2026-12-20 | 2026-12-27 | define | first over-scoped lesson confused me; plain version solid |
| CW: fertility fills the window sooner (link to Topic 01) | solid | 2026-12-20 | 2026-12-27 | predict | — |
| CW: lost in the middle; instructions first, question last | solid | 2026-12-20 | 2026-12-27 | predict | still says model "remembers" |
| Emb: TRAINING vs EMBEDDING (using) — re-embed, never "train on my docs" | fumbled | 2026-12-20 | next session | define | said "train the model on the articles" twice, right after correction; re-taught with geocoder analogy (converter ≠ database), answered right immediately — retest cold |
| Emb: semantic search pipeline + rules (same model, chunking, hybrid, re-embed) | shaky | 2026-12-20 | 2026-12-23 | design | search phase vague; rules beyond chunking missing; Q6 diagnosis without fix |
| Emb: limits + storage math (negation, numbers, jargon; dims ≠ tokens) | shaky | 2026-12-20 | 2026-12-23 | predict | calc unfinished; "768 tokens"; negation cause missing |
| Emb: one-hot vs embeddings | shaky | 2026-12-20 | 2026-12-23 | define | final: only 1 of 2 differences (compactness missing); earlier copy-pasted |
| Emb: token IDs carry no meaning | solid | 2026-12-20 | 2026-12-27 | define | — |
| Emb: how embeddings learn (company it keeps) | solid | 2026-12-20 | 2026-12-27 | define | — |
| Emb: cosine values + why direction | solid | 2026-12-20 | 2026-12-27 | predict | reason slightly vague ("more trustable"); skipped hand calc |
| Emb: vector arithmetic + bias | solid | 2026-12-20 | 2026-12-27 | predict | show the calculation |

## History
<!-- One line per recall attempt: date · topic · question type · result · what I missed -->
- 2026-12-19 · Tokenization final test · Q1 BPE encode `bacat` → correct · Q2 bytes vs tokens → mostly ("mostly" no info lost; decode path not stated) · Q3 special tokens → partial (no CSV analogy) · Q4 fertility → cause right, fix missing · Q5 space-attach → reason right, side effect missed · Q6 Unigram → didn't know
- 2026-12-20 · warm-up · special tokens (cold) → problem + example right, mechanism missing · Unigram vs BPE (cold) → direction roughly right, details vague
- 2026-12-20 · Context Window final test · Q1 definition → vague, input+output missing · Q2 re-send → correct · Q3 cut-off causes → 1 of 2 · Q4 Hindi fertility → strong cause chain · Q5 ordering → correct · Q6 cost of full history → cost named (improved), fix incomplete
- 2026-12-20 · Embeddings final test · Q1 IDs → correct · Q2 one-hot vs emb → 1 of 2 · Q3 context learning → correct, own words · Q4 cosine → correct · Q5 design → chunking strong, "train the model" wrong, rules thin · Q6 debug → cause roughly right, "trained" again, no fix
