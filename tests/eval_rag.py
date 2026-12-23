import json, sys

sys.path.insert(0, "builder")

from rag_basic import ask

data = json.load(open("tests/questions.json"))

hits = 0

for i, item in enumerate(data, 1):

    answer, sources = ask(item["question"])

    ok = (
    any(item["source"] in s for s in sources)
    if item["source"] is not None
    else False
)

    hits += ok

    print(f"{i:2}. {'HIT ' if ok else 'MISS'} | {item['question']}")

    print(f"    expected: {item['source']}  got: {sources}")

    print(f"    answer: {answer[:150]}\n")

print(
    f"Retrieval: {hits}/{len(data)} questions returned "
    "the right source in the top 3"
)