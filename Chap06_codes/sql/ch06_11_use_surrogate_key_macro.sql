select
    {{ generate_surrogate_key(['customer_id', 'load_date']) }} as customer_sk,
    customer_id,
    load_date,
    first_name,
    last_name
from raw.customers
