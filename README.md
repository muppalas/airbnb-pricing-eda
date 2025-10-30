# Optimal Pricing Analysis of Airbnb Listings in Dallas

## Project Overview

This project uses real Airbnb listing data for Dallas to explore how nightly prices vary by location, room type, and amenities. The goal is to help Airbnb hosts set smarter prices, based on data, to maximize their earnings.

## Data Source

- The raw dataset (`listings.csv`) comes from [InsideAirbnb](http://insideairbnb.com/get-the-data.html).
- Data includes listing details such as price, location, number of bedrooms, types of rooms, and list of amenities.

## Key Questions

- What’s the price distribution for Airbnb listings in Dallas?
- Which neighborhoods are the most expensive?
- How do features like room type and presence of WiFi affect price?
- What factors most strongly link to higher nightly prices?

## How To Run The Project

1. Download the `listings.csv` for Dallas from InsideAirbnb and place it in the `/data/` folder.
2. Make sure you have Python (3.7+) installed.
3. Open a Terminal (or cmd) and install requirements (ideally in a virtual environment): run 
pip install -r requirements.txt
4. Run the analysis script:
python main.py
5. Generated charts will be saved in the `/images/` folder.
6. View your findings in `main.py` print-outs or by reviewing the plots.

## Analysis Steps

- Data cleaning: Remove formatting from price, filter out extreme outliers.
- Summary stats: Show average prices and most common amenities.
- Visualizations:
- Price distribution histogram
- Top 10 neighborhoods by average price bar chart
- Boxplot of price by room type
- Boxplot: impact of WiFi on price
- Insight summary: What drives higher earnings? What recommendations for hosts?

## Example Recommendations

- Listings with WiFi earn on average \$X more per night.
- The highest prices are in [Neighborhood Names].
- “Entire home/apt” listings command the biggest premium.

## Author

Sneha  
Computer Science / Data Science Student

## License

MIT