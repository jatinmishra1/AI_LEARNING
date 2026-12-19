# Revision Log (Leitner)

Rules: fumbled → due next session · shaky → ~3 days · solid → ~1 week, then ~1 month.
A fumble resets the topic to "next session". Each revisit is harder: define → predict → debug → design.

## Due / schedule
| Topic | Confidence | Last reviewed | Next due | Level reached | Notes on gaps |
|-------|------------|---------------|----------|---------------|---------------|
| Tok: special tokens (why plain-text markers fail) | shaky (correct right after re-teach; confirm cold) | 2026-12-19 | next session | define | CSV/delimiter analogy was never explained from zero; re-taught 2026-12-19 with CSV + "User:" example. Retest the reason |
| Tok: Unigram vs BPE | fumbled | 2026-12-19 | next session | define | didn't know (name-level only per course) |
| Tok: space sticks to next word — side effect | shaky | 2026-12-19 | 2026-12-22 | define | gave reason, missed "same word → several IDs" |
| Tok: fertility → cost/speed + fixing it | shaky | 2026-12-19 | 2026-12-22 | predict | cause chain good; no actual fix proposed |
| Tok: bytes vs token IDs, pipeline order | shaky | 2026-12-19 | 2026-12-22 | predict | was confused; fixed this session; said "info lost mostly" |
| Tok: OpenAI encodings r50k→o200k + trade-off | shaky | 2026-12-19 | 2026-12-22 | define | states the change, not the effect |
| Tok: BPE training + encoding by hand | solid | 2026-12-19 | 2026-12-26 | predict | — |

## History
<!-- One line per recall attempt: date · topic · question type · result · what I missed -->
- 2026-12-19 · Tokenization final test · Q1 BPE encode `bacat` → correct · Q2 bytes vs tokens → mostly ("mostly" no info lost; decode path not stated) · Q3 special tokens → partial (no CSV analogy) · Q4 fertility → cause right, fix missing · Q5 space-attach → reason right, side effect missed · Q6 Unigram → didn't know
