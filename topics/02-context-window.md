# 02 — Context Window

Course section: second topic (the course gave no sub-topics; scope planned at SDE 2–4 level) · Dates: 2026-12-19 → 2026-12-20

## 1. Core mental model
A whiteboard of fixed size. For ONE reply, everything must fit on it: instructions + whole chat
history + new message + the reply being written. Measured in tokens (Topic 01).
The model has no memory: the board is wiped after every reply, and the app re-writes the full
history every turn. "Memory" in a chat = the app re-sending everything.

## 2. Why it exists / why it's limited
Not infinite because:
- **Work** grows faster than the text: 2× text ≈ 4× work, 10× ≈ 100×.
- **Memory** on the serving computer grows with every token, per user → fewer users per machine → more cost.
- **Practice**: the model only trained on texts up to some length; beyond it, quality drops.
(The deeper "how" belongs to later topics.)
Storing chat text in a DB is cheap; the expensive part is the model re-reading it every turn.

## 3. Internal execution flow (what a real app does every message)
```mermaid
flowchart TD
  U[user message] --> R[retrieve 2-3 relevant document pieces]
  R --> A[add message to recent history]
  A --> C["count tokens with the model's OWN tokenizer"]
  C --> B{fits budget? window − instructions − reserved reply room}
  B -- no --> D[move oldest messages into a summary; never drop instructions, pinned facts, new question, reply room]
  D --> C
  B -- yes --> S[send: instructions → pinned facts → summary → recent → documents → question]
  S --> M[model reply, capped by reply limit]
  M --> H[store reply in chat history DB]
```
Board layout: 1 instructions (start) · 2 pinned key facts · 3 summary of old chat · 4 recent
messages word for word · 5 relevant documents · 6 new question (end) · 7 reserved reply room.

## 4. Key numbers
- Input + output must fit the window. Separate max reply length too (GPT-4o: 128,000 window, 16,384 max reply).
- Windows: GPT-3.5-turbo (orig) 4,096 · GPT-4 (orig) 8,192 · GPT-4o 128,000 · GPT-4.1 ~1,000,000.
- ~100 tokens ≈ 75 English words → 128k ≈ a 300-page book (much less for Hindi/Tamil: fertility).
- Budget: 8,000 window − 500 instructions − 1,500 reply = 6,000 for history + message.

## 5. Implementation pattern
Before each call: count → compare with budget → trim oldest / summarize → send with a reply limit.
Pin key facts (name, account type) when first mentioned. Fixed parts first so provider prompt caching
can discount the repeated start.

## 6. Connections
- Topic 01: window is counted in tokens; high fertility (Hindi) fills it sooner → old messages dropped sooner;
  count with the model's own tokenizer or the budget is wrong.
- Stateless model = stateless REST API: every request carries everything; any server can answer; scales.
- Big documents → retrieval (RAG) = open-book exam: bring only the relevant pages to the desk.

## 7. Misconceptions & traps
- The model does NOT drop or squeeze text itself. Too-big input → request rejected; too little room
  left → reply cut off mid-sentence. Trimming is the APP's job, and it drops whole OLDEST messages.
- Never drop the latest message — it is the user's current question.
- "Fits in the window" ≠ "used well": lost in the middle — start and end are used best.
  Advertised window ≥ effective window. More context is not automatically better.
- The model doesn't "remember" the start better — it USES the start and end better.
- A summary can drop the exact detail you need → pin key facts separately.
- Even dropping all history can't help if one document alone exceeds the budget → shrink it
  (retrieve relevant parts, summarize), bigger-window model, or tell the user.

## 8. Interview-critical takeaways
- Why does a short late message cost a lot? Whole history re-sent and re-read every turn.
- Why can't windows be infinite? Work ~square, memory per token per user, training length.
- Reply cut mid-sentence? Hit the reply limit, or the window filled.
- Design a chatbot's context: sections above + budget check + pinned facts + summary + retrieval + prompt caching.
- Always state the cost per message of a design.

## 9. Where I struggled
- Over-scoped lesson (attention/KV cache) confused me — out of scope for this topic.
- Q1 definition was vague; didn't say input AND output both count.
- Reply cut-off causes: named "window full" but missed "reply limit"; thought slowness cuts replies.
- Repeatedly missed COST as a reason (twice), then got it in the final test.
- "What the app must do" vs "what happens if it does nothing" — answered the second.
- Fixes: chose "summarize / ask again" over pinning key facts.
- Still says the model "remembers".
