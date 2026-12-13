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
table_id = 'stg_film' # Modify the necessary table name: stg_customer, stg_city etc.

client = bigquery.Client(project=project_id)

print("Connected to BigQuery!")

# # SQL Query

# Create a BigQuery client
client = bigquery.Client(project=project_id)

# Define your SQL query here

query = '''
WITH base AS (
    SELECT *
    FROM `project-b69b667e-1aa5-4f2f-9e9.pagila_productionpublic.film`
),
final AS (
    SELECT
        film_id,
        title AS film_title,
        description AS film_description,
        language_id AS film_language_id,
        original_language_id AS film_original_language_id,
        rental_duration AS film_rental_duration,
        rental_rate AS film_rental_rate,
        length AS film_length,
        replacement_cost AS film_replacement_cost,
        rating AS film_rating,
        DATETIME(last_update) AS film_last_update,
        TO_JSON_STRING(special_features) AS film_special_features,
        fulltext AS film_fulltext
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
    bigquery.SchemaField('film_id', 'INTEGER'),
    bigquery.SchemaField('film_title', 'STRING'),
    bigquery.SchemaField('film_description', 'STRING'),
    bigquery.SchemaField('film_language_id', 'INTEGER'),
    bigquery.SchemaField('film_original_language_id', 'INTEGER'),
    bigquery.SchemaField('film_rental_duration', 'INTEGER'),
    bigquery.SchemaField('film_rental_rate', 'NUMERIC'),
    bigquery.SchemaField('film_length', 'INTEGER'),
    bigquery.SchemaField('film_replacement_cost', 'NUMERIC'),
    bigquery.SchemaField('film_rating', 'STRING'),
    bigquery.SchemaField('film_last_update', 'DATETIME'),
    bigquery.SchemaField('film_special_features', 'STRING'),
    bigquery.SchemaField('film_fulltext', 'STRING'),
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
    print('Staging films:', row.total)

