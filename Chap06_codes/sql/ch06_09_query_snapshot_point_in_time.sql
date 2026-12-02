-- the state of every employee as of 1 March 2025
select *
from snapshots.employees_snapshot
where dbt_valid_from <= '2025-03-01'
  and (dbt_valid_to > '2025-03-01' or dbt_valid_to is null);
