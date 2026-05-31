import pandas as pd

# Read JSON Lines file
df = pd.read_json(
    "data/Amazon_review.json",
    lines=True
)

# Show columns
print(df.columns)

# Save CSV
df.to_csv(
    "data/amazon.csv",
    index=False
)

print("Converted successfully!")