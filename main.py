import pandas as pd
import numpy as np
import os

# Create output directory if needed
if not os.path.exists('data'):
    os.makedirs('data')

# Load data
df = pd.read_csv('data/listings.csv')

print("Initial shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.head(3))

# 1. Clean the 'price' column
df['price'] = df['price'].replace({'\$':'', ',':''}, regex=True)
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# 2. Remove rows with missing or zero price
df = df[df['price'].notnull() & (df['price'] > 0)]

# 3. Remove outliers (top 1% of price)
price_cutoff = df['price'].quantile(0.99)
df = df[df['price'] <= price_cutoff]

# 4. Optionally drop listings missing critical info
critical_cols = ['neighbourhood', 'room_type', 'minimum_nights']
df = df.dropna(subset=critical_cols)

# 5. Save cleaned data
df.to_csv('data/listings_clean.csv', index=False)

# 6. Print summary
print("After cleaning, shape:", df.shape)
print(df.describe(include='all'))

print("Data cleaning complete! Cleaned data saved to data/listings_clean.csv")
