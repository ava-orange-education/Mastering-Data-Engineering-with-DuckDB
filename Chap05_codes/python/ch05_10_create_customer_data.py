import pandas as pd
import duckdb
from datetime import datetime, timedelta
import numpy as np
import dlt

def create_customer_data() -> pd.DataFrame:
    """Create sample customer data"""
    np.random.seed(42)
    n_customers = 10000

    customer_data = {
        'customer_id': range(1, n_customers + 1),
        'first_name': np.random.choice(['John', 'Jane', 'Mike', 'Sarah', 'David', 'Lisa', 'Chris', 'Emma'], n_customers),
        'last_name': np.random.choice(['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis'], n_customers),
        'email': [f'customer{i}@example.com' for i in range(1, n_customers + 1)],
        'age': np.random.randint(18, 80, n_customers),
        'city': np.random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia'], n_customers),
        'state': np.random.choice(['NY', 'CA', 'IL', 'TX', 'AZ', 'PA'], n_customers),
        'registration_date': pd.date_range(start='2020-01-01', end='2024-01-01', periods=n_customers).date,
        'total_orders': np.random.randint(0, 50, n_customers),
        'total_spent': np.round(np.random.uniform(0, 5000, n_customers), 2),
        'customer_segment': np.random.choice(['Bronze', 'Silver', 'Gold', 'Platinum'], n_customers, p=[0.4, 0.3, 0.2, 0.1])
    }

    return pd.DataFrame(customer_data)
