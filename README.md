# Tokyo Airbnb Price Deviation Analysis

## Question
How does pricing vary among comparable listings in Tokyo, and what characterizes the outliers?

## Methodology
1. **Data preparation**: Converted price from string to float and dropped rows with missing price.
2. **Benchmark and deviation calculation**: Established a price benchmark per market segment (neighborhood and room type), using median over mean due to right-skewed price distribution. Expressed each listing's deviation as a percentage to normalize comparisons across segments with different price levels.
3. **Outlier definition**: The IQR method flagged 2,533 listings (7.8%) as overpriced outliers and produced a lower bound threshold of -146.81%, which is below the mathematical floor of -100% (price cannot go below 0), so 2,526 underpriced outliers were instead defined as the bottom 7.8% of listings to match the proportion of overpriced outliers. Outliers were filtered to likely active listings (non-zero reviews and non-null rating) before characterization.
4. **Hypothesis testing**: Patterns in the top 15 outliers per tail were tested against the full likely active outlier populations to compare each group's neighborhood and room type distribution against the overall market.

## Key findings
- Room type is associated with underpriced outliers (p < 0.0001) but not with overpriced outliers (p = 0.093)
- Shibuya Ku is overrepresented among underpriced outliers (p < 0.0001; outlier rate = 9.8% vs market rate = 7.1%), while Kita Ku shows no statistically significant difference among overpriced outliers (p = 0.263; outlier rate = 2.7% vs market rate = 3.2%), indicating that underpricing clusters in Shibuya Ku, while overpricing does not concentrate in any neighborhood
- Price deviations peak around -20%, indicating that more listings are priced slightly below their segment median than exactly on it

## Limitations
- The 7.8% cutoff used to define underpriced outliers was not statistically calculated and was instead chosen for comparability with overpriced outliers
- Neighborhoods and room types tested for statistical significance were chosen based on patterns in the top 15 outliers per tail, so a different sample size could have surfaced stronger candidates
- This dataset does not capture the nuanced experiential factors (e.g., tourist attraction proximity or safety perception) that shape guest decision-making, constraining its practical ability to explain price variation

## Future work
Identify the factors that matter most to guests when choosing vacation lodging and evaluate listings against them directly, rather than using neighborhood or room type as a proxy.

## Data
[Inside Airbnb](http://insideairbnb.com/) — Tokyo, Japan, scraped June 30, 2026.

## Reproducing this analysis
1. Download Tokyo listings data from Inside Airbnb (listings.csv.gz)
2. Place it in a data/ folder in the project root
3. Run load_data.py to clean the data and save it to SQLite
4. Open notebooks/01_price_deviation_analysis.ipynb