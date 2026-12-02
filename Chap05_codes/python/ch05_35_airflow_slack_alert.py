from airflow.providers.slack.operators.slack_webhook import SlackWebhookOperator

alert_task = SlackWebhookOperator(
    task_id="send_slack_alert",
    slack_webhook_conn_id="slack_connection",
    message=":x: DuckDB ETL DAG failed! Check Airflow logs for details.",
    channel="#data-alerts",
    trigger_rule="one_failed",
)

run_pipeline_task >> alert_task
