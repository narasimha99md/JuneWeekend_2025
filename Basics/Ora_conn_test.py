import oracledb

# Connect to Oracle DB
connection = oracledb.connect(
    user="system",
    password="Admin12345",
    dsn="localhost:1521/xe"
)

# Create a cursor
cursor = connection.cursor()

# Execute a query
cursor.execute("SELECT * FROM emp")

# Fetch all rows
rows = cursor.fetchall()

# Print results
for row in rows:
    print(row)

# Clean up
cursor.close()
connection.close()
