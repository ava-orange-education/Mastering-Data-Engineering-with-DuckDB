with open("faulty_data.csv", "w") as f:
    f.write("""id,name,age
1,Alice,30
2,Bob,twenty five
3,Charlie,
4,"Dan, Jr.",45,1
5,Eve
6,,28""")

#once the file faulty_data.csv is created run the below

import duckdb
con = duckdb.connect()
df = con.execute("""
     SELECT * FROM read_csv('faulty_data.csv',
        store_rejects = TRUE)
""").fetchdf()

reject_scans = con.execute("SELECT * FROM reject_scans").fetchdf()
print("Reject Scan Details:")
print(reject_scans)

reject_errors = con.execute("SELECT * FROM reject_errors").fetchdf()
print("Reject Errors:")
print(reject_errors)
