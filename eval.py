from search import search
from ask import ask

# 1) Retrieval evaluation: does the right document appear in the top 3?
RETRIEVAL_TESTS = [
    ("How long do refunds take?",        "refunds.md"),
    ("Can I return a final sale item?",  "refunds.md"),
    ("How much is next-day delivery?",   "shipping.md"),
    ("How do I reset my password?",      "accounts.md"),
    ("How long is the warranty?",        "warranty.md"),
    ("Which countries do you ship to?",  "shipping.md"),
    ("How do I delete my account?",      "accounts.md"),
    ("What does the warranty exclude?",  "warranty.md"),
]

hits = 0
for question, expected in RETRIEVAL_TESTS:
    sources = [src for src, _, _ in search(question, k=3)]
    ok = expected in sources
    hits += ok
    print(f"{'PASS' if ok else 'FAIL'}  {question}  -> {sources}")
print(f"\nRetrieval hit rate @3: {hits}/{len(RETRIEVAL_TESTS)}")

# 2) Failure cases: the system should behave safely
print("\n--- Failure cases ---")
print("No answer in docs:", ask("What is the CEO's favourite colour?")[0])
print("Ambiguous:        ", ask("How long does it take?")[0])
