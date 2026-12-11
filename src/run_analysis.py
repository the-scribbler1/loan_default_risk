import getpass
import re

import mysql.connector

# Read the SQL file and strip out the comments
with open("sql/02_analysis.sql", encoding="utf-8") as f:
    text = f.read()
text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
statements = [s.strip() for s in text.split(";") if s.strip()]

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("MySQL password: "),
)
cursor = conn.cursor()

lines = []
query_number = 0
for statement in statements:
    cursor.execute(statement)
    if cursor.with_rows:
        query_number += 1
        columns = [c[0] for c in cursor.description]
        lines.append(f"QUERY {query_number}")
        lines.append(" | ".join(columns))
        for row in cursor.fetchall():
            lines.append(" | ".join(str(value) for value in row))
        lines.append("")

conn.commit()
cursor.close()
conn.close()

report = "\n".join(lines)
with open("notes/day4_results.txt", "w", encoding="utf-8") as f:
    f.write(report)
print(report)