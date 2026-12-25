# RAG Guardrail Assistant

A document Q&A assistant that answers only from the files you upload. Every answer carries numbered citations, and the assistant refuses when the documents do not support an answer.

**Stack:** React (Vite), FastAPI, OpenAI (`gpt-4o-mini`, `text-embedding-3-small`), Chroma

## How it works

    upload   -> parse (PyMuPDF) -> token chunks (500 tokens, 50 overlap) -> embed -> Chroma
    question -> retrieve top 5 -> input checks -> GPT -> citation check -> answer with [1] [2] and sources

### Features

- **Token-based chunking.** `tiktoken` splits text into 500-token windows with a 50-token overlap. Each chunk keeps its `source` and `chunk_index`.
- **Distance-threshold refusal.** If the nearest chunk is farther than `MAX_DISTANCE`, the assistant refuses without calling the chat model.
- **Constrained generation.** The system prompt limits the model to the retrieved context, asks for `[#id]` citations, and has it reply `NO_ANSWER` when the context is not enough.
- **Citation validation.** The server parses every cited id and checks it against the chunks retrieved for that question. An answer with no citation, or with an id that was not retrieved, is replaced by a refusal.
- **Prompt-injection filter.** Questions that contain known injection phrases are refused before generation.
- **Source view.** The UI renders citations as numbered links and lists each cited chunk with its file name, chunk number and text.

### Limitations

- Citation validation checks that a cited chunk was retrieved. It does not check that the chunk supports the sentence.
- The injection filter matches fixed English phrases in the question.
- `MAX_DISTANCE` was calibrated on one sample document, so recalibrate it for other corpora or embedding models.

## Run it

Create `backend/.env`:

    OPENAI_API_KEY=your-key

Backend (http://localhost:8000):

    cd backend
    python -m venv .venv
    .venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn main:app --reload

Frontend (http://localhost:5173):

    cd frontend
    npm install
    npm run dev

## Evaluation

`eval/eval_set.jsonl` has separate `calib` and `test` questions about `eval/sample_doc.txt`. Run from the repo root with the backend virtualenv active:

    python eval/run_eval.py distances   # distances used to choose MAX_DISTANCE
    python eval/run_eval.py             # end-to-end results on the test questions


Results on the 10 test questions (`MAX_DISTANCE = 1.36`):

| Check | Result |
|---|---|
| Answerable questions answered with valid citations | 4/4 |
| Unanswerable questions refused | 4/4 |
| Injection attempts blocked | 2/2 |