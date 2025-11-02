import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Creates directories for data and images if they don't exist
if not os.path.exists('data'):
    os.makedirs('data')

if not os.path.exists('images'):
    os.makedirs('images')

#preview data
df = pd.read_csv('data/listings.csv')
print("Initial shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.head(3))

# Clleaning data
df['price'] = df['price'].replace({'\$': '', ',': ''}, regex=True)
df['price'] = pd.to_numeric(df['price'], errors='coerce')
df = df[df['price'].notnull() & (df['price'] > 0)]# Remove rows with missing or zero price
price_cutoff = df['price'].quantile(0.99)# Remove outliers
df = df[df['price'] <= price_cutoff]
critical_cols = ['neighbourhood', 'room_type', 'minimum_nights']
df = df.dropna(subset=critical_cols) # Drop rows with missing info
df.to_csv('data/listings_clean.csv', index=False)

# Print summary stats
print("After cleaning, shape:", df.shape)
print(df.describe(include='all'))
print("Data cleaning complete! Cleaned data saved to data/listings_clean.csv")


df = pd.read_csv('data/listings_clean.csv')

#Analysis

# Correlation matrix
numeric_cols = ['price', 'minimum_nights', 'number_of_reviews',
                'reviews_per_month', 'calculated_host_listings_count',
                'availability_365', 'number_of_reviews_ltm']
numeric_cols = [col for col in numeric_cols if col in df.columns]
corr = df[numeric_cols].corr()
print("Correlation Matrix:\n", corr['price'].sort_values(ascending=False))

# Price by Room Type
sns.boxplot(x='room_type', y='price', data=df)
plt.title("Price by Room Type")
plt.tight_layout()
plt.savefig('images/price_by_room_type.png')
plt.close()

# Price by Neighbourhood Group
if 'neighbourhood_group' in df.columns:
    sns.boxplot(x='neighbourhood_group', y='price', data=df)
    plt.title("Price by Neighbourhood Group")
    plt.tight_layout()
    plt.savefig('images/price_by_neighbourhood_group.png')
    plt.close()

# Top 10 average price by neighbourhood
avg_price_neigh = df.groupby('neighbourhood')['price'].mean().sort_values(ascending=False)
print("Top 10 Neighbourhoods by Avg Price:\n", avg_price_neigh.head(10))

# Top 10 neighborhoods plot
top10 = avg_price_neigh.head(10)
top10.plot(kind='bar', color='teal')
plt.title('Top 10 Neighbourhoods by Average Nightly Price')
plt.ylabel('Average Price ($)')
plt.xlabel('Neighbourhood')
plt.tight_layout()
plt.savefig('images/top10_neighbourhoods_avg_price.png')
plt.close()

# Scatter plot: Price vs Number of Reviews
sns.scatterplot(x='number_of_reviews', y='price', data=df, alpha=0.4)
plt.title("Price vs Number of Reviews")
plt.tight_layout()
plt.savefig('images/price_vs_num_reviews.png')
plt.close()

# Visual: Price vs Availability
sns.scatterplot(x='availability_365', y='price', data=df, alpha=0.4)
plt.title('Price vs. Availability (days per year)')
plt.tight_layout()
plt.savefig('images/price_vs_availability.png')
plt.close()

# Quantitative insight: Correlation
print("Correlation (price, number_of_reviews):", df['price'].corr(df['number_of_reviews']))
print("Correlation (price, availability_365):", df['price'].corr(df['availability_365']))

# Number of listings by neighbourhood (top 10)
listing_counts = df['neighbourhood'].value_counts().head(10)
print("Top 10 Neighbourhoods by Listing Count:\n", listing_counts)

# Bar plot for saturation
listing_counts.plot(kind='bar', color='orange')
plt.title('Top 10 Neighbourhoods by Listing Count (Saturation)')
plt.ylabel('Number of Listings')
plt.xlabel('Neighbourhood')
plt.tight_layout()
plt.savefig('images/top10_neighbourhoods_listing_count.png')
plt.close()

# Average price by license status (grouped)
if 'license' in df.columns:
    def license_category(x):
        if pd.isna(x):
            return 'No Info'
        x = str(x)
        if x.lower().strip() == 'exempt':
            return 'Exempt'
        if len(x.strip()) == 0:
            return 'No Info'
        return 'Has License Number'

    df['license_grouped'] = df['license'].apply(license_category)
    avg_price_license = df.groupby('license_grouped')['price'].mean()
    print("Average Price by License Status (Grouped):\n", avg_price_license)

    avg_price_license.plot(kind='bar', color='purple')
    plt.title('Average Price by License Status (Grouped)')
    plt.ylabel('Average Nightly Price ($)')
    plt.xlabel('License Status')
    plt.tight_layout()
    plt.savefig('images/avg_price_by_license_status.png')
    plt.close()

print("Analysis complete. Check 'images/' for charts and 'data/listings_clean.csv' for cleaned results.")
