# University Salary Metrics

A desktop salary management and calculation application built with Python, wxPython and MySQL. It calculates and stores salary information for different categories of university staff through a graphical user interface.

This is a**learning project**. I built it to practice Python, database work and data automation, and to add to my portfolio.

> **Note:** The salary formulas in this project are illustrative only. They do not reflect any real university pay policy.

## Features

- Dashboard window with a button for each staff category
- Six salary pages: Professor, Doctorate, Masters, Postgraduate, Senior NASU and Junior NASU
- Each page takes a Staff ID, first and last name, hours worked, number of dependents (1 to 4) and hourly pay rate
- Calculates a total salary and shows it in the window
- Saves each record to a MySQL database
- Basic input checking, with an error message shown in the window instead of a crash
- Database credentials are kept in a private `.env` file, not in the code

## Technologies

- Python 3
- wxPython (graphical interface)
- MySQL (database)
- mysql-connector-python (Python to MySQL connection)
- python-dotenv (loads database settings from `.env`)

## Project files

| File | Purpose |
|---|---|
| `Dashboard.py` | Main window. Start the app from here |
| `ProfSalary.py`, `DoctSalary.py`, `MastersSalary.py`, `PostGsalary.py`, `SNASUsalary.py`, `JNASUsalary.py` | One salary page per staff category |
| `db_config.py` | Opens the MySQL connection using settings from `.env` |
| `Create_Database_Table_Query.py` | Creates the database and the six tables |
| `requirements.txt` | Python packages needed |
| `.env.example` | Template for the database settings |

## Database setup

The app uses a MySQL database called `UNIVERSITYSALARYMETRICS` with six tables, one per staff category. Each table has these columns:

| Column | Type |
|---|---|
| StaffID | INT (primary key) |
| FirstName | VARCHAR(255) |
| LastName | VARCHAR(255) |
| BasicSalary | INT |
| Dependent | INT |
| HourlyPayRate | INT |
| HoursWorked | INT |
| TotalSalary | INT |

The database and tables are created by running `Create_Database_Table_Query.py` (see below).

## How to install and run

You need Python 3 and a MySQL server installed and running on your computer.

1. Download or clone this repository.
2. Install the packages:

   ```
   pip install -r requirements.txt
   ```

3. Make a copy of `.env.example` and name it `.env`. Fill in your own MySQL details:

   ```
   DB_HOST=localhost
   DB_USER=your_username
   DB_PASSWORD=your_password_here
   DB_NAME=UNIVERSITYSALARYMETRICS
   ```

   Never upload your real `.env` file. It is already listed in `.gitignore`.

4. Create the database and tables (only needed once):

   ```
   python Create_Database_Table_Query.py
   ```

5. Start the app:

   ```
   python Dashboard.py
   ```

## Screenshots

Screenshots will be added in the `screenshots/` folder.

## What I learned

- Building a desktop interface with wxPython
- Connecting Python to MySQL and running INSERT queries with parameters
- Keeping database passwords out of source code using environment variables
- Organising a project so someone else can install and run it

## Possible improvements

Things I know could be better and may come back to:

- Name the columns in every INSERT statement instead of relying on column order
- Store money values as DECIMAL instead of INT
- Combine the six identical tables into one table with a staff category column
- Add a date column to each record
- Add SELECT and UPDATE features so records can be viewed and edited
- Generate Excel reports from the data using Pandas and OpenPyXL