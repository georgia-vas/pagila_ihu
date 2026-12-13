#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Import BigQuery library and initialize the client

from google.cloud import bigquery

project_id = 'project-b69b667e-1aa5-4f2f-9e9'

client = bigquery.Client(project=project_id)

print('BigQuery client created successfully!')


# In[ ]:


# Create the reporting table with revenue per customer
# Aggregate by day, month and year
# Exclude GOODFELLAS SALUTE and zero-revenue payments

query = '''
CREATE OR REPLACE TABLE
`project-b69b667e-1aa5-4f2f-9e9.reporting_db.rep_revenue_per_customer_and_period`
AS

WITH payments AS (
    SELECT
        p.customer_id,
        DATE(p.payment_date) AS payment_date,
        p.payment_amount
    FROM `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_payment` AS p

    LEFT JOIN `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_rental` AS r
        ON p.rental_id = r.rental_id

    LEFT JOIN `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_inventory` AS i
        ON r.inventory_id = i.inventory_id

    LEFT JOIN `project-b69b667e-1aa5-4f2f-9e9.staging_db.stg_film` AS f
        ON i.film_id = f.film_id

    WHERE (f.film_title IS NULL
       OR f.film_title != 'GOODFELLAS SALUTE')
       AND p.payment_amount > 0
),

revenue_per_customer AS (
    SELECT
        customer_id,
        'Day' AS reporting_period,
        DATE_TRUNC(payment_date, DAY) AS reporting_date,
        SUM(payment_amount) AS total_revenue
    FROM payments
    GROUP BY 1, 2, 3

    UNION ALL

    SELECT
        customer_id,
        'Month' AS reporting_period,
        DATE_TRUNC(payment_date, MONTH) AS reporting_date,
        SUM(payment_amount) AS total_revenue
    FROM payments
    GROUP BY 1, 2, 3

    UNION ALL

    SELECT
        customer_id,
        'Year' AS reporting_period,
        DATE_TRUNC(payment_date, YEAR) AS reporting_date,
        SUM(payment_amount) AS total_revenue
    FROM payments
    GROUP BY 1, 2, 3
)

SELECT
    r.customer_id,
    d.reporting_period,
    d.reporting_date,
    r.total_revenue
FROM revenue_per_customer AS r

INNER JOIN `project-b69b667e-1aa5-4f2f-9e9.reporting_db.reporting_periods_table` AS d
    ON r.reporting_period = d.reporting_period
    AND r.reporting_date = d.reporting_date
'''


# In[ ]:


# Execute SQL query and update the reporting table in BigQuery

query_job = client.query(query)
query_job.result()

print('Reporting table rep_revenue_per_customer_and_period created successfully!')

