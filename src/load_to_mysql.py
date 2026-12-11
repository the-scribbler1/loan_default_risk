import csv
import getpass

import mysql.connector

CSV_PATH = "data/german_credit_clean.csv"

# Read the CSV
with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    rows = [tuple(row) for row in reader]

# "default" is a reserved word in MySQL, so the table calls it is_default
columns = ["is_default" if col == "default" else col for col in header]

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("MySQL password: "),
    database="loan_default",
)
cursor = conn.cursor()

# Start fresh so the script can be rerun safely
cursor.execute("TRUNCATE TABLE credit_applications")

placeholders = ", ".join(["%s"] * len(columns))
insert_sql = (
    f"INSERT INTO credit_applications ({', '.join(columns)}) "
    f"VALUES ({placeholders})"
)
cursor.executemany(insert_sql, rows)
conn.commit()

cursor.execute("SELECT COUNT(*), ROUND(AVG(is_default) * 100, 1) FROM credit_applications")
count, default_rate = cursor.fetchone()
print(f"Loaded {count} rows. Default rate: {default_rate}%")

cursor.close()
conn.close()