import pandas as pd

# Load dataset
df = pd.read_csv("data/electronics_product.csv")

print("Original Shape:", df.shape)

# Remove duplicate products
df = df.drop_duplicates(subset=["name"])

# Remove rows with missing product names
df = df.dropna(subset=["name"])

# Fill missing values
df["ratings"] = df["ratings"].fillna(0)
df["no_of_ratings"] = df["no_of_ratings"].fillna(0)
df["discount_price"] = df["discount_price"].fillna("₹0")
df["actual_price"] = df["actual_price"].fillna("₹0")

# Convert prices to numbers
def clean_price(price):
    if isinstance(price, str):
        price = (
            price.replace("₹", "")
                 .replace(",", "")
                 .strip()
        )
    try:
        return float(price)
    except:
        return 0

df["discount_price"] = df["discount_price"].apply(clean_price)
df["actual_price"] = df["actual_price"].apply(clean_price)

# Keep useful columns
df = df[
    [
        "name",
        "main_category",
        "sub_category",
        "ratings",
        "no_of_ratings",
        "discount_price",
        "actual_price",
        "image",
        "link"
    ]
]

# Save cleaned dataset
df.to_csv("data/cleaned_products.csv", index=False)

print("Cleaned Shape:", df.shape)
print("Saved as data/cleaned_products.csv")