import csv
import getpass
import os

import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("MySQL password: "),
    database="loan_default",
)
cursor = conn.cursor()
os.makedirs("exports", exist_ok=True)

for name in ["v_applicant_risk_profile", "credit_applications"]:
    cursor.execute(f"SELECT * FROM {name}")
    columns = [c[0] for c in cursor.description]
    with open(f"exports/{name}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(cursor.fetchall())
    print(f"Wrote exports/{name}.csv")

cursor.close()
conn.close()