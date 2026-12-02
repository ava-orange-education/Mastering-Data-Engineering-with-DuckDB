--If this query returns any rows, the test fails, indicating that there are invalid future dates in the data
select *
from dim_customers
where signup_date > current_date
