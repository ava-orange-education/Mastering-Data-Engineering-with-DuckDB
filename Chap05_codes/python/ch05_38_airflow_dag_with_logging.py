from datetime import datetime, timedelta
import logging
from airflow import DAG
# Use the provider-style import for PythonOperator to avoid deprecated import warnings
from airflow.providers.standard.operators.python import PythonOperator


def run_dlt_pipeline():
   logger = logging.getLogger("dlt_customer_pipeline")
   logger.setLevel(logging.INFO)
   # import heavy/external libs inside the callable so the DAG file can be parsed
   # even if those libs are not installed in the environment used by the scheduler/webserver
   try:
       import duckdb
       import pandas as pd
       import os
   except Exception as e:
       # Log and re-raise so the task fails loudly when executed
       print("Missing dependency in DAG runtime:", e)
       raise

   logger.info("Task started")

   # Generate synthetic data
   today = datetime.today()
   data = pd.DataFrame({
       "customer_id": [101, 102, 103, 104, 105],
       "customer_name": ["Alice", "Bob", "Charlie", "David", "Eve"],
       "region": ["US", "CA", None, "UK", "INVALID"],
       "purchase_amount": [250, 150, 300, 400, 100],
       "transaction_date": [
           (today - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(5)
       ]
   })

   logger.info("Generated synthetic dataframe with %d rows", len(data))

   # Transform using DuckDB (lightweight SQL on dataframe)
   con = duckdb.connect()
   con.register('data', data)
   clean_data = con.execute(
       "SELECT * FROM data WHERE region IS NOT NULL AND region NOT IN ('INVALID', '')"
   ).fetchdf()

   logger.info("Filtered data: %d rows remaining after cleaning", len(clean_data))

   # Persist locally under AIRFLOW_HOME/data
   airflow_home = os.environ.get("AIRFLOW_HOME", "/Users/username/airflow")
   out_dir = os.path.join(airflow_home, "data")
   os.makedirs(out_dir, exist_ok=True)
   out_file = os.path.join(out_dir, f"customer_data_{today.strftime('%Y%m%d')}.csv")

   # Write as CSV to avoid extra dependencies (parquet would need pyarrow/fastparquet)
   try:
       clean_data.to_csv(out_file, index=False)
       size = os.path.getsize(out_file)
       logger.info("Wrote cleaned customer data to: %s (size=%d bytes)", out_file, size)
   except Exception as e:
       logger.exception("Failed to write CSV output: %s", e)
       raise

# Define the DAG
with DAG(
   dag_id="dlt_customer_pipeline",
   description="A simple DAG to orchestrate a dlt data load",
   start_date=datetime(2025, 1, 1),
       schedule="@daily",
   catchup=False,
   default_args={
       "owner": "airflow",
       "retries": 1,
       "retry_delay": timedelta(minutes=5),
   },
   tags=["duckdb", "local"],
) as dag:

   run_pipeline_task = PythonOperator(
       task_id="run_dlt_customer_pipeline",
       python_callable=run_dlt_pipeline,
   )
