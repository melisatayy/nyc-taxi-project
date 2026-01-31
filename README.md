# End-to-End NYC Taxi Data Pipeline

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"/>
  <img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/Mage_AI-6C47FF?style=for-the-badge&logo=mage&logoColor=white" alt="Mage AI"/>
  <img src="https://img.shields.io/badge/Looker_Studio-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Looker Studio"/>
</p>

<p align="center">
  <a href="https://lookerstudio.google.com/s/lh6FLibeHsU">View Live Dashboard</a>
</p>

---

## Project Overview

**The goal of this project is to build an end-to-end data pipeline and analytics solution to analyze NYC Yellow Taxi trip data, uncover operational insights, and provide actionable recommendations for optimizing pricing strategies and driver allocation.**

Ride-sharing and taxi services generate massive amounts of trip data daily. This data contains valuable information about customer behavior, peak demand hours, pricing patterns, and geographic trends. By building a robust data pipeline and implementing dimensional modeling, companies can transform raw data into actionable business intelligence.

This project processes **100,000 NYC Yellow Taxi trip records** from March 2016, applying industry-standard ETL processes and creating a star schema data warehouse optimized for analytical queries.

---

## Data Source

| Resource | Link |
|----------|------|
| **Dataset** | [NYC Taxi & Limousine Commission - TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) |
| **Data Dictionary** | [Yellow Taxi Trip Records Data Dictionary (PDF)](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) |
| **Time Period** | March 2016 |
| **Records** | 100,000 trips |

---

## Data Model

The raw data was transformed into a **Star Schema** with 7 dimension tables and 1 fact table for optimized analytical queries:

<p align="center">
  <img src="images/data_model.png" alt="Star Schema Data Model" width="700"/>
</p>

| Table Type | Tables | Purpose |
|------------|--------|---------|
| **Fact Table** | `fact_trips` | Core trip metrics with foreign keys |
| **Dimension Tables** | `dim_datetime`, `dim_pickup_location`, `dim_dropoff_location`, `dim_passenger`, `dim_rate_code`, `dim_payment_type`, `dim_vendor` | Descriptive attributes for filtering and grouping |

---

## Key Findings & Insights

### Overall Performance Metrics

| Metric | Value |
|--------|-------|
| **Total Revenue** | $1.1 Million |
| **Total Trips** | 100,000 |
| **Average Trip Distance** | 2.8 miles |
| **Average Fare Amount** | $22.1 |
| **Average Tip Amount** | $1.8 |

### Revenue by Rate Code

**Key Insight:** Negotiated and out-of-city trips generate 5-7x more revenue per trip but represent only 5% of total volume.

| Rate Code | Avg Revenue/Trip | Volume | Insight |
|-----------|------------------|--------|---------|
| **Nassau/Westchester** | $120 | ~1% | Out-of-city trips command premium pricing |
| **Negotiated Rate** | $110 | ~1% | Pre-agreed pricing for airport and long-distance rides |
| **Newark** | $65 | ~1% | Airport route with consistent revenue |
| **JFK Airport** | $52 | ~3% | Flat rate trips with predictable revenue |
| **Standard Rate** | $15 | ~95% | Highest volume but lowest per-trip revenue |

**Recommendation:** Develop a corporate booking platform for negotiated rates. These trips show the highest per-trip revenue and represent an underserved market segment.

---

### Payment Type Analysis

**Key Finding:** Credit card payments generate significantly higher tip amounts compared to cash transactions.

| Payment Type | Percentage | Average Revenue |
|--------------|------------|-----------------|
| Credit Card | 66.5% | $45 |
| Cash | 33.2% | $21 |
| No Charge | <1% | $5 |
| Dispute | <1% | $3 |

Credit card users show higher average revenue per trip, likely due to the convenience of adding tips during card transactions. Cash passengers frequently skip tipping altogether.

**Recommendation:** Create driver incentives for promoting credit card payments. The higher tip rate per credit card transaction translates to significant additional driver income annually across the taxi fleet.

---

### Temporal Patterns

**Key Finding:** Peak hours between 6-9 PM generate substantially more trips than off-peak times. Trip volume drops significantly during early morning hours (3-6 AM).

| Time Period | Trip Volume | Strategic Action |
|-------------|-------------|------------------|
| **4-6 AM** | Lowest | Reduce driver allocation |
| **6-9 AM** | High | Position near business districts |
| **12-2 PM** | Moderate | Standard allocation |
| **6-9 PM** | Highest | Maximum driver deployment |
| **After 9 PM** | Declining | Gradual reduction |

**Recommendation:** Implement dynamic pricing during peak hours (6-9 PM) where demand exceeds supply. Pre-position drivers based on time-of-day demand patterns.

---

### Geographic Insights

The geographic distribution map shows trip density concentrated primarily in:

- **Manhattan** - Highest concentration of pickups and dropoffs
- **Brooklyn** - Secondary hub with significant activity
- **Airport Routes** - JFK and Newark represent only 3% of trips but generate 12% of revenue

**Recommendation:** Pre-position drivers near high-demand areas based on time of day. Focus resources on top pickup locations which account for a disproportionate share of total trips.

---

## Summary of Recommendations

|   | Recommendation | Expected Impact |
|---|----------------|-----------------|
| 1 | **Dynamic Pricing** - Implement surge pricing during peak hours (6-9 PM) | Increased revenue during high-demand periods |
| 2 | **Credit Card Incentives** - Driver rewards for promoting card payments | Higher tip earnings for drivers |
| 3 | **Strategic Positioning** - Time-based driver allocation near demand centers | Reduced idle time, increased trip frequency |
| 4 | **Airport Route Focus** - Prioritize JFK and Newark routes | Higher revenue per trip |
| 5 | **Corporate Booking Platform** - Expand negotiated rate offerings | Access to highest-revenue market segment |

---

## Architecture & Tech Stack

### Pipeline Flow

```
Raw CSV 
→ Mage AI (ETL Orchestration)
   • Extract
   • Transform (Python)
   • Load (PostgreSQL)
→ Looker Studio (Visualization)
```

| Stage | Technology | Purpose |
|-------|------------|---------|
| **Orchestration** | Mage AI | ETL pipeline management and scheduling |
| **Storage** | PostgreSQL | Analytical data warehouse |
| **Containerization** | Docker | Reproducible development environment |
| **Transformation** | Python, Pandas | Data cleaning and dimensional modeling |
| **Visualization** | Looker Studio | Interactive dashboard and reporting |

---

## Dashboard

The interactive dashboard provides real-time filtering and analysis capabilities across all key metrics.

<p align="center">
  <img src="images/dashboard_preview.png" alt="Uber Data Performance & Revenue Dashboard" width="900"/>
</p>

<p align="center">
  <a href="https://lookerstudio.google.com/s/lh6FLibeHsU">View Live Dashboard on Looker Studio</a>
</p>

**Dashboard Features:**
- **KPI Cards**: Total Revenue, Record Count, Average Trip Distance, Average Fare Amount, Average Tip Amount
- **Geographic Map**: Trip density visualization across NYC boroughs
- **Rate Code Analysis**: Average revenue comparison by trip type
- **Payment Insights**: Distribution and revenue by payment method
- **Hourly Trends**: Trip volume patterns throughout the day
- **Interactive Filters**: Filter by Vendor ID, Payment Type, Rate Code, Trip Distance

---

## Project Structure

```
uber-data-analytics/
├── data/
│   ├── uber_data.csv                    # Raw source data (100K records)
│   ├── uber_with_geo.csv                # Processed with geo data
│   └── table_analytics_for_looker.csv   # Final analytics export
├── images/
│   ├── data_model.png                   # Star schema diagram
│   └── dashboard_preview.png            # Dashboard screenshot
├── mage_uber_project/                   # Mage AI project files
│   ├── data_loaders/                    # Extract stage
│   ├── transformers/                    # Transform stage
│   └── data_exporters/                  # Load stage
├── sql_scripts/
│   └── uber_analytics.sql               # Analytics queries
├── Uber_Data_Pipeline.ipynb             # Data modeling development notebook
├── docker-compose.yml                   # Container orchestration
└── README.md
```
---

## Cloud Deployment (Optional)

While this project runs locally for cost efficiency, the architecture is cloud-ready:

| Local | Cloud Alternative |
|-------|-------------------|
| Docker PostgreSQL | Google BigQuery / AWS Redshift |
| Local Mage AI | Mage AI on GCP / AWS |
| CSV Export | BigQuery Direct Connection |
| Docker Compose | Kubernetes / Cloud Run |

The Mage pipeline code includes commented BigQuery exporters for easy cloud migration.

---

## Author

**Melis Atay**  
[LinkedIn](https://www.linkedin.com/in/melis-atay1/) | [GitHub](https://github.com/melisatayy)


---

## Acknowledgments

- [NYC Taxi & Limousine Commission](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) for the open dataset
- [NYC TLC Yellow Taxi Data Dictionary](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) for field documentation
- [Mage AI](https://www.mage.ai/) for the modern data pipeline framework
- Inspired by [Darshil Parmar's Uber Data Engineering Project]
