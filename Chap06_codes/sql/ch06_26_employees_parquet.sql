{{ config(
    materialized='external',
    format='parquet',
    location='s3://dbt-duckdb-sample-bucket/dbt-duckdb-output/employees.parquet') }}

with raw_data as (
    select
        -- DuckDB reads nested JSON objects as STRUCT columns, so nested fields
        -- are reached with dot notation rather than a JSON extraction function
        employee.id                               as employee_id,
        employee.name                             as employee_name,
        employee.position                         as position,
        employee.department.id                    as department_id,
        employee.department.name                  as department_name,
        -- dot notation nests arbitrarily deep
        employee.department.manager.id            as manager_id,
        employee.department.manager.name          as manager_name,
        employee.department.manager.contact.email as manager_email,
        employee.department.manager.contact.phone as manager_phone,
        -- projects is a LIST; len() returns its length without unnesting it
        len(employee.projects)                    as projects_count,
        current_date                              as processed_date,
        -- partition keys, written into the output as real columns
        extract(year  from current_date)          as year,
        extract(month from current_date)          as month,
        extract(day   from current_date)          as day
    -- referencing the source rather than a hardcoded path lets dbt track lineage
    from {{ source('raw_lake', 'employees_raw') }}
),

final as (
    select * from raw_data
)

select * from final
