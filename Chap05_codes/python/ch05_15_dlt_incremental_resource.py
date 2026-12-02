@dlt.resource(name="customers_raw", write_disposition="append")
def customer_data_incremental(
    registration_date=dlt.sources.incremental("registration_date", initial_value="2020-01-01")):
    df = create_customer_data()
    # dlt automatically filters to only records newer than the last run's cursor value
    df = df[pd.to_datetime(df["registration_date"]) > pd.to_datetime(registration_date.start_value)]

    if not df.empty:
        yield df

pipeline = dlt.pipeline(
    pipeline_name="customer_pipeline",
    destination="duckdb",
    dataset_name="customer_data"
)

load_info = pipeline.run(customer_data_incremental())
print(load_info)
