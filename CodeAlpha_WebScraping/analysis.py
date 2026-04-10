import pandas as pd

# Load dataset
df = pd.read_csv("quotes_dataset.csv")

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())

# Summary stats
print("\nSummary:")
print(df.describe())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

#top authors
print("\nTop Authors:")
print(df["Author"].value_counts().head(5))

#most common tags
print("\nMost Common Tags:")
print(df["Tags"].value_counts().head(5))

#total quotes
print("\nTotal Quotes:", len(df))