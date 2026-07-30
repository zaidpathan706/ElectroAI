import os
import sys
import pandas as pd
import chromadb

# Allow importing from the project root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.embeddings import get_embedding

# Load the cleaned dataset
df = pd.read_csv("data/cleaned_products.csv")

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="vectorstore")

# Create or get collection
collection = client.get_or_create_collection(name="electronics_products")

print(f"Loaded {len(df)} products")

for index, row in df.iterrows():

    # Convert the row into searchable text
    text = " ".join(str(value) for value in row.values if pd.notna(value))

    embedding = get_embedding(text)

    collection.add(
        ids=[str(index)],
        embeddings=[embedding],
        documents=[text],
        metadatas=[{"row": index}]
    )

    if (index + 1) % 100 == 0:
        print(f"{index + 1} products indexed")

print("✅ Vector database created successfully!")