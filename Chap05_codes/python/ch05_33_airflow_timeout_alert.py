def alert_on_timeout(context):
    """Runs when the task fails, including when execution_timeout is exceeded."""
    task_id = context["task_instance"].task_id
    print(f"ALERT: {task_id} failed or exceeded its one-hour limit")
    # send a Slack or email notification here

run_pipeline_task = PythonOperator(
    task_id="run_dlt_customer_pipeline",
    python_callable=run_dlt_pipeline,
    execution_timeout=timedelta(hours=1),
    on_failure_callback=alert_on_timeout,
)
