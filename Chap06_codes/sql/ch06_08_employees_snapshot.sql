-- snapshots/employees_snapshot.sql
{% snapshot employees_snapshot %}

{{
    config(
        target_schema='snapshots',
        unique_key='employee_id',
        strategy='check',
        check_cols=['position', 'department_id', 'manager_id']
    )
}}

select
    employee.id                    as employee_id,
    employee.position              as position,
    employee.department.id         as department_id,
    employee.department.manager.id as manager_id
from {{ source('raw_lake', 'employees_raw') }}

{% endsnapshot %}
