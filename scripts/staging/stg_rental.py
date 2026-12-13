#!/usr/bin/env python
# coding: utf-8

# # Setup - Install Libraries

# # Import libraries

# Import libraries
from google.cloud import bigquery
import pandas as pd
from pandas_gbq import to_gbq

print('Libraries imported successfully')

# Set your Google Cloud project ID and BigQuery dataset details

project_id = 'project-b69b667e-1aa5-4f2f-9e9' # Edit with your project id
dataset_id = 'staging_db' # Modify the necessary schema name: staging_db, reporting_db etc.
table_id = 'stg_rental' # Modify the necessary table name: stg_customer, stg_city etc.

client = bigquery.Client(project=project_id)

print("Connected to BigQuery!")

# # SQL Query

# Create a BigQuery client
client = bigquery.Client(project=project_id)

# Define your SQL query here

query = '''
WITH base AS (
    SELECT *
    FROM `project-b69b667e-1aa5-4f2f-9e9.pagila_productionpublic.rental`
),
final AS (
    SELECT
        rental_id,
        rental_date,
        inventory_id,
        customer_id,
        DATETIME(return_date) AS rental_return_date,
        staff_id AS rental_staff_id,
        DATETIME(last_update) AS rental_last_update
    FROM base
)
SELECT * FROM final
'''

# Execute the query and store the result in a dataframe
df = client.query(query).to_dataframe()

# Explore some records
df.head()

# # Write to BigQuery

# Define the full table ID
full_table_id = f"{project_id}.{dataset_id}.{table_id}"

# Define table schema based on the project description

schema = [
    bigquery.SchemaField('rental_id', 'INTEGER'),
    bigquery.SchemaField('rental_date', 'TIMESTAMP'),
    bigquery.SchemaField('inventory_id', 'INTEGER'),
    bigquery.SchemaField('customer_id', 'INTEGER'),
    bigquery.SchemaField('rental_return_date', 'DATETIME'),
    bigquery.SchemaField('rental_staff_id', 'INTEGER'),
    bigquery.SchemaField('rental_last_update', 'DATETIME'),
]

# Create a BigQuery client
client = bigquery.Client(project=project_id)

# Check if the table exists
def table_exists(client, full_table_id):
    try:
        client.get_table(full_table_id)
        return True
    except Exception:
        return False

# Write the dataframe to the table (overwrite if it exists, create if it doesn't)
if table_exists(client, full_table_id):
    # If the table exists, overwrite it
    destination_table = f"{dataset_id}.{table_id}"
    # Write the dataframe to the table (overwrite if it exists)
    to_gbq(df, destination_table, project_id=project_id, if_exists='replace')
    print(f"Table {full_table_id} exists. Overwritten.")
else:
    # If the table does not exist, create it
    job_config = bigquery.LoadJobConfig(schema=schema)
    job = client.load_table_from_dataframe(df, full_table_id, job_config=job_config)
    job.result()  # Wait for the job to complete
    print(f"Table {full_table_id} did not exist. Created and data loaded.")

check_query = f"""
SELECT COUNT(*) AS total
FROM `{full_table_id}`
"""

result = client.query(check_query, location="EU").result()

for row in result:
    print('Staging rentals:', row.total)

