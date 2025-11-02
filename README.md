# Airbnb Pricing & Listing Insights – New York City

## Overview

This project provides an actionable, data-driven analysis of Airbnb listings in New York City (NYC). By exploring what drives nightly pricing and market saturation, it aims to deliver insights for new and existing hosts, property managers, and anyone interested in short-term rental dynamics.

---

## Why This Dataset?

**Short-term rentals are transforming urban housing and travel.** NYC is one of the world’s most competitive rental markets, with thousands of properties and diverse neighborhoods. The [InsideAirbnb dataset](http://insideairbnb.com/get-the-data.html) was chosen because:
- It is real, public, and periodically updated (ensuring relevance).
- It contains rich features: price, room type, review counts, location, and more.
- NYC’s diversity allows for nuanced analysis of neighborhoods, price competition, and demand—all meaningful business levers for hosts.

---

## Why Is This Project Important?

- **Hosts and property owners need to understand what drives pricing premiums (location, room type, reviews, etc.) to maximize occupancy and revenue.**
- **Investors and analysts use such data to determine the most promising locations and predict short-term rental returns.**
- **Understanding market saturation and regulatory elements (like licensing) is increasingly vital in compliance-heavy cities.**
- **The analysis process demonstrates key data science skills valued by employers: data cleaning, exploratory data analysis (EDA), visualization, and translating data into business recommendations.**

---

## Key Business Questions Tackled

1. **What are the main factors that influence nightly price for Airbnb listings in NYC?**
   - Correlation and boxplot analysis revealed that room type and neighborhood have the strongest impact on price, while review activity and availability signal demand and market premium.

2. **Which neighborhoods and property types offer the highest price potential, and which are most saturated (competitive)?**
   - Analysis of average prices and listing densities enables prospective hosts to target neighborhoods with less competition or premium pricing.

3. **How are demand signals (reviews per month, availability) related to pricing?**
   - Charts and stats highlight if more-reviewed or more-available listings are priced differently—helping decode real-world hosting strategy.

4. **Does having a license or “exempt” status correlate with higher nightly rates or other listing characteristics?**
   - Regulatory insight for owners and city planners, not just data for data’s sake.

---

## Data Processing & Methods

- Loaded, cleaned, and prepped over 36,000 listing rows.
- Removed entries with zero/invalid prices or missing key features.
- Outlier removal (top 1% price).
- Aggregated and visualized price distribution, neighborhood and room type effects, review volumes, and licensing status.

---

## Results & Insights

- **Location and property type are the biggest price drivers.** (e.g., Civic Center and “Entire home/apt” listings top the price charts.)
- **Certain neighborhoods are highly saturated, suggesting intense price competition.**
- **Review count and listing availability have a weak-to-moderate relationship with price, indicating both demand and market dynamics at play.**
- **Listings with regulatory info (“Exempt” or License) do not always command premium prices, making compliance more of a risk/legal rather than pricing strategy factor.**

Visuals for all questions are provided in `/images/`; cleaned data is saved in `/data/listings_clean.csv`.

---

## How To Run

1. Clone this repo.
2. Download NYC’s `listings.csv` from Inside Airbnb and place it in `/data/`.
3. Install requirements:
    ```
    pip install -r requirements.txt
    python main.py
    ```
4. View results/plots in `/images/`.

---

## Author

Sneha Muppala  
B.S. Computer Science, Data Science Track

**Contact:** [LinkedIn](https://www.linkedin.com/in/muppalasneha/) | snehalathamuppala@gmail.com

