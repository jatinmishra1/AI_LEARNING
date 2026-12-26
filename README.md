# AI Learning

My notes from learning AI/ML engineering from first principles: how things work
internally, how to implement them, and how they behave in production.

## Structure

| Folder / file | What's inside |
|---|---|
| `topics/` | One compact note per topic: mental model, internal flow, key numbers, traps, interview takeaways |
| `code/` | Python implementations and experiments, one folder per topic |
| `progress.md` | Topics completed so far |
| `revision-log.md` | Spaced-repetition log: what's solid, what needs revision |
| `assessments/` | Cumulative tests across topics |

## Topics

1. [Tokenization](topics/01-tokenization.md): tokens and IDs, Byte Pair Encoding, bytes, fertility, special tokens, OpenAI encodings
2. [Context Window](topics/02-context-window.md): what fits, why it's limited, input + output budget, lost in the middle, managing context in an app
3. [How machines represent meaning](topics/03-embeddings.md): vectors, one-hot, bag of words, embeddings, cosine similarity, semantic search

## Running the code

```bash
python -m venv .venv
.venv\Scripts\python -m pip install tiktoken
.venv\Scripts\python code\01-tokenization\dry_run.py "Hi there!"
```
