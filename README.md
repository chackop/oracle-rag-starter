# RAG with Oracle AI Database (Python starter)

Store document embeddings in Oracle AI Database, retrieve them with
vector search in SQL, and answer questions with citations.

## Prerequisites
- Docker, Python 3.11+, an Anthropic API key (or adapt ask.py to another LLM)

## Supported versions
- Oracle AI Database Free 23ai or later (gvenzl/oracle-free image)
- Python packages pinned in requirements.txt

## Setup
1. docker compose up -d   (wait for "DATABASE IS READY TO USE!")
2. python -m venv .venv && source .venv/bin/activate
3. pip install -r requirements.txt
4. cp .env.example .env   (add your API key)
5. python schema.py && python ingest.py

## Run
python ask.py "How long do refunds take?"
Expected: an answer citing [refunds.md]

## Evaluate
python eval.py   -> retrieval hit rate + failure-case behaviour

## Cleanup
docker compose down -v   (removes the database and its data)

## Troubleshooting
- Connection refused: database still starting; check docker compose logs
- ORA-01017 (login denied): check DB_USER / DB_PASSWORD in .env
- VECTOR type not recognised: use a 23ai+ image
