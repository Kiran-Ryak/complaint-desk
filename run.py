from desk.loader import load_complaints

complaints, refused = load_complaints("data/complaints.csv")
print(f"loaded {len(complaints)} complaints successfully,refused {len(refused)} complaints due to validation errors.")
for r in refused:
    print(" ",r["row"], "- ",r["reason"])