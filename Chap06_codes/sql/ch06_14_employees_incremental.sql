-- models/employees_incremental.sql
{{ config(
    materialized='incremental',
    unique_key='employee_id'
) }}

select
    employee.id   as employee_id,
    employee.name as employee_name,
    current_date  as processed_date
from read_json_auto('s3://dbt-duckdb-sample-bucket/employees_*.json')

{% if is_incremental() %}

  -- only on incremental runs: keep rows newer than what has already been loaded
  where current_date > (select max(processed_date) from {{ this }})

{% endif %}
