import pandas as pd
import chromadb

# Load cleaned dataset
df = pd.read_csv("data/cleaned_products.csv")

# Create persistent ChromaDB database
client = chromadb.PersistentClient(path="vectorstore")

collection = client.get_or_create_collection(
    name="electronics_products"
)

# Add products
for index, row in df.iterrows():

    document = f"""
    Product Name: {row['name']}
    Category: {row['main_category']}
    Sub Category: {row['sub_category']}
    Price: ₹{row['discount_price']}
    Original Price: ₹{row['actual_price']}
    Rating: {row['ratings']}
    Reviews: {row['no_of_ratings']}
    """

    collection.add(
        ids=[str(index)],
        documents=[document],
        metadatas=[{
            "name": row["name"],
            "price": row["discount_price"],
            "rating": row["ratings"]
        }]
    )

print(f"Successfully indexed {len(df)} products.")
