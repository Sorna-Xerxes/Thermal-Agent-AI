import pandas as pd

print("Loading train.csv...")

df = pd.read_csv("data/train.csv")

print(f"Original rows: {len(df):,}")

# Create a representative random sample
sample = df.sample(
    n=1000000,
    random_state=42
)

sample.to_csv(
    "data/train_sample.csv",
    index=False
)

print(f"Sample rows: {len(sample):,}")
print("Saved to data/train_sample.csv")