# Pagila Analytics — IHU Capstone Project

**Course:** Data Analytics in Modern Corporate Business  
**University:** International Hellenic University

## Project Overview

This project implements an end-to-end data analytics pipeline using PostgreSQL, Google Cloud Datastream, BigQuery, Python, Tableau Public, and Metabase.

## Data Pipeline

- **Data Integration:** PostgreSQL to Google BigQuery using Google Cloud Datastream.
- **Staging Layer:** 15 Python scripts in [scripts/staging](scripts/staging).
- **Reporting Layer:** 2 Python scripts in [scripts/reporting](scripts/reporting).

## Tableau Public Dashboard

[**View the Pagila Analytics Dashboard**](https://public.tableau.com/app/profile/georgia.vas8096/viz/DataAnalyticsinModernCorporateBusiness_17972841849490/PagilaAnalyticsDashboard)

The dashboard includes four interactive visualizations covering revenue trends, average revenue by weekday, top 5 customers, and monthly unique customers.

## Metabase Visualizations

The following visualizations were created in Metabase Open Source using the BigQuery reporting tables.

1. [Revenue Trend by Reporting Period](metabase_screenshots/01_revenue_trend.png)
2. [Average Revenue per Weekday](metabase_screenshots/02_avg_revenue_weekday.png)
3. [Top 5 Customers by Revenue](metabase_screenshots/03_top5_customers.png)
4. [Unique Customers per Month](metabase_screenshots/04_unique_customers.png)

## Answers

The answers to all four capstone questions, including the revenue percentage calculation, are available in [answers.txt](answers.txt).
