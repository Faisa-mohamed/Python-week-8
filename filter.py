# filter.py
# Step-by-step data analysis for the CORD-19 regional metadata dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
import os

# -------------------------------
# PART 0: SAFE FILE LOADING
# -------------------------------

# Full path to your CSV
csv_path = r"C:\Users\HP\Desktop\Python week 8\Python-week-8\region_metadata.csv"

if not os.path.exists(csv_path):
    print(f"❌ File not found at: {csv_path}")
    sys.exit()

# Load your dataset
df = pd.read_csv(csv_path)
print("✅ Data loaded successfully!")

# -------------------------------
# PART 1: DATA EXPLORATION
# -------------------------------

print("\nFirst 5 rows:")
print(df.head())
print("\nShape of dataset:", df.shape)
print("\nData types:")
print(df.dtypes)
print("\nMissing values per column:")
print(df.isnull().sum())

# -------------------------------
# PART 2: DATA CLEANING & PREPARATION
# -------------------------------

# Convert date column to datetime if exists
if "publish_time" in df.columns:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year

# Create a word count column for abstracts if exists
if "abstract" in df.columns:
    df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))

# Save cleaned version
cleaned_path = os.path.join(os.path.dirname(csv_path), "cleaned_regional_metadata.csv")
df.to_csv(cleaned_path, index=False)
print(f"\n✅ Cleaned data saved as {cleaned_path}")

# -------------------------------
# PART 3: BASIC ANALYSIS & VISUALIZATION
# -------------------------------

# Publications by year
if "year" in df.columns:
    year_counts = df["year"].value_counts().sort_index()
    plt.figure(figsize=(8, 5))
    sns.barplot(x=year_counts.index, y=year_counts.values)
    plt.title("Number of Publications by Year")
    plt.xlabel("Year")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

# Top journals
if "journal" in df.columns:
    top_journals = df["journal"].value_counts().head(10)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=top_journals.values, y=top_journals.index)
    plt.title("Top 10 Journals Publishing COVID-19 Research")
    plt.xlabel("Number of Papers")
    plt.ylabel("Journal")
    plt.tight_layout()
    plt.show()

print("\n✅ Analysis complete!")
