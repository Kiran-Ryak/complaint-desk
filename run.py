import asyncio

from desk.llm import make_client, classify
from desk.loader import load_complaints

complaints, refused = load_complaints("data/complaints.csv")
print(f"loaded {len(complaints)} complaints successfully,refused {len(refused)} complaints due to validation errors.")
for r in refused:
    print(" ",r["row"], "- ",r["reason"])

client, model = make_client()
first= complaints[0]
triage, usage = asyncio.run(classify(client, model, first.text))
print("\n complaint text:", first.text)
print(" triage result:", triage)
print(" usage:", usage)