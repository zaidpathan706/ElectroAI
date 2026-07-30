from services.retriever import retrieve_products

results = retrieve_products("gaming laptop under 70000")

for i, product in enumerate(results, start=1):
    print(f"\nResult {i}")
    print(product)