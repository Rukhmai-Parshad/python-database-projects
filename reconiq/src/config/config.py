"""
Application configuration for ReconIQ.
"""

# ==========================================================
# Database Configuration
# ==========================================================

DB_HOST = "localhost"

DB_PORT = 3306

DB_USER = "root"

DB_PASSWORD = "root@12345"

DB_NAME = "reconiq_db"

# ==========================================================
# Input Files
# ==========================================================

INPUT_FILE_A = "data/input/employees.csv"

INPUT_FILE_B = "data/input/employees_updated.csv"

# ==========================================================
# Output
# ==========================================================

OUTPUT_DIRECTORY = "data/output"

CSV_REPORT_NAME = "reconciliation_report.csv"

EXCEL_REPORT_NAME = "reconciliation_report.xlsx"

JSON_REPORT_NAME = "reconciliation_report.json"

# ==========================================================
# Dataset Configuration
# ==========================================================

KEY_COLUMN = "EmployeeID"

EXPECTED_COLUMNS = [
    "EmployeeID",
    "Name",
    "Department",
    "Salary"
]

SOURCE_TYPE = "CSV"

# ==========================================================
# Logging
# ==========================================================

LOG_FILE = "logs/reconiq.log"

# ==========================================================
# Job Status
# ==========================================================

STATUS_RUNNING = "RUNNING"

STATUS_COMPLETED = "COMPLETED"

STATUS_FAILED = "FAILED"

# ==========================================================
# Comparison Status
# ==========================================================

MATCH = "MATCH"

MISMATCH = "MISMATCH"

MISSING_IN_A = "MISSING_IN_A"

MISSING_IN_B = "MISSING_IN_B"