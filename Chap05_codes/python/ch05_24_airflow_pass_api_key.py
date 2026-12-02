def run_dlt_pipeline(api_key: str):
    import os
    os.environ["SOURCES__MY_API__API_KEY"] = api_key
    # dlt now picks the key up from the environment

PythonOperator(
    task_id="run_pipeline",
    python_callable=run_dlt_pipeline,
    op_kwargs={"api_key": "{{ var.value.my_api_key }}"},
)
