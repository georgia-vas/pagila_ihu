#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Import BigQuery library and initialize the client
from google.cloud import bigquery

project_id = 'project-b69b667e-1aa5-4f2f-9e9'

client = bigquery.Client(project=project_id)

print('BigQuery client created successfully!')


# In[ ]:


# Create reporting table with daily, monthly and yearly revenue
# Exclude GOODFELLAS SALUTE and include periods with zero revenue

query = '''
CREATE OR REPLACE TABLE
`project-b69b667e-1aa5-4f2f-9e9.reporting_db.rep_revenue_per_period`
AS

WITH payments AS (
    SELECT
        p.payment_id,
        DATE(p.payment_date) AS payment_date,
        p.payment_amount
    FROM `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_payment` AS p

    LEFT JOIN `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_rental` AS r
        ON p.rental_id = r.rental_id

    LEFT JOIN `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_inventory` AS i
        ON r.inventory_id = i.inventory_id

    LEFT JOIN `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_film` AS f
        ON i.film_id = f.film_id

    WHERE f.film_title IS NULL
       OR f.film_title != 'GOODFELLAS SALUTE'
),

revenue_per_period AS (
    SELECT
        'Day' AS reporting_period,
        DATE_TRUNC(payment_date, DAY) AS reporting_date,
        SUM(payment_amount) AS total_revenue
    FROM payments
    GROUP BY 1, 2

    UNION ALL

    SELECT
        'Month' AS reporting_period,
        DATE_TRUNC(payment_date, MONTH) AS reporting_date,
        SUM(payment_amount) AS total_revenue
    FROM payments
    GROUP BY 1, 2

    UNION ALL

    SELECT
        'Year' AS reporting_period,
        DATE_TRUNC(payment_date, YEAR) AS reporting_date,
        SUM(payment_amount) AS total_revenue
    FROM payments
    GROUP BY 1, 2
)

SELECT
    d.reporting_period,
    d.reporting_date,
    COALESCE(r.total_revenue, 0) AS total_revenue
FROM `project-b69b667e-1aa5-4f2f-9e9.reporting_db.reporting_periods_table` AS d

LEFT JOIN revenue_per_period AS r
    ON d.reporting_period = r.reporting_period
    AND d.reporting_date = r.reporting_date

WHERE d.reporting_period IN ('Day', 'Month', 'Year')
'''


# In[ ]:


# Execute SQL query and update the reporting table in BigQuery

query_job = client.query(query)
query_job.result()

print('Reporting table rep_revenue_per_period created successfully!')

