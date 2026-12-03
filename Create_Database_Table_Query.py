from db_config import get_connection

db_connection = get_connection()


db_cursor = db_connection.cursor()

# Create database if it doesn't exist
db_cursor.execute(
    "CREATE DATABASE IF NOT EXISTS UNIVERSITYSALARYMETRICS"
)

print("Database created successfully!")

# Select the database
db_cursor.execute("USE UNIVERSITYSALARYMETRICS")

# Create all six tables
tables = {
    "ProfSalary": """
        CREATE TABLE IF NOT EXISTS ProfSalary (
            StaffID INT PRIMARY KEY,
            FirstName VARCHAR(255),
            LastName VARCHAR(255),
            BasicSalary INT,
            Dependent INT,
            HourlyPayRate INT,
            HoursWorked INT,
            TotalSalary INT
        )
    """,

    "PostGsalary": """
        CREATE TABLE IF NOT EXISTS PostGsalary (
            StaffID INT PRIMARY KEY,
            FirstName VARCHAR(255),
            LastName VARCHAR(255),
            BasicSalary INT,
            Dependent INT,
            HourlyPayRate INT,
            HoursWorked INT,
            TotalSalary INT
        )
    """,

    "JNASUsalary": """
        CREATE TABLE IF NOT EXISTS JNASUsalary (
            StaffID INT PRIMARY KEY,
            FirstName VARCHAR(255),
            LastName VARCHAR(255),
            BasicSalary INT,
            Dependent INT,
            HourlyPayRate INT,
            HoursWorked INT,
            TotalSalary INT
        )
    """,

    "SNASUsalary": """
        CREATE TABLE IF NOT EXISTS SNASUsalary (
            StaffID INT PRIMARY KEY,
            FirstName VARCHAR(255),
            LastName VARCHAR(255),
            BasicSalary INT,
            Dependent INT,
            HourlyPayRate INT,
            HoursWorked INT,
            TotalSalary INT
        )
    """,

    "MastersSalary": """
        CREATE TABLE IF NOT EXISTS MastersSalary (
            StaffID INT PRIMARY KEY,
            FirstName VARCHAR(255),
            LastName VARCHAR(255),
            BasicSalary INT,
            Dependent INT,
            HourlyPayRate INT,
            HoursWorked INT,
            TotalSalary INT
        )
    """,

    "DoctSalary": """
        CREATE TABLE IF NOT EXISTS DoctSalary (
            StaffID INT PRIMARY KEY,
            FirstName VARCHAR(255),
            LastName VARCHAR(255),
            BasicSalary INT,
            Dependent INT,
            HourlyPayRate INT,
            HoursWorked INT,
            TotalSalary INT
        )
    """
}

# Execute table creation queries
for table_name, query in tables.items():
    db_cursor.execute(query)
    print(table_name, "created successfully!")

# Display all tables
db_cursor.execute("SHOW TABLES")

print("\nTables in UNIVERSITYSALARYMETRICS:")

for table in db_cursor:
    print(table[0])

# Close connection
db_cursor.close()
db_connection.close()