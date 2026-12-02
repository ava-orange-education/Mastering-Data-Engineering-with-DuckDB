customer_df["loyalty_score"] = np.random.randint(0, 100, len(customer_df))
load_info = pipeline.run(customer_df, table_name="customers_raw")
