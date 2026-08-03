# ReconIQ – Data Reconciliation Engine

ReconIQ is a modular Python-based Data Reconciliation Engine designed to compare datasets from different sources, identify inconsistencies, generate reconciliation reports, and maintain a complete audit trail of every reconciliation job.

The project simulates a real-world reconciliation workflow used in banking, finance, insurance, ERP systems, and enterprise data integration, where data from multiple systems must be validated and compared before making business decisions.

Unlike a simple CSV comparison tool, ReconIQ provides a structured reconciliation pipeline including dataset validation, database integration, reconciliation history, audit logging, report generation, and result tracking.

---

# Key Features

### Dataset Import

- Import CSV files
- Import Excel files (.xlsx)
- Automatic file type detection
- File existence validation

### Dataset Validation

- Empty dataset validation
- Required column validation
- Primary key validation
- Duplicate key detection
- Missing primary key detection

### Database Integration

- Store imported data sources
- Create reconciliation jobs
- Save comparison results
- Maintain reconciliation history
- Store generated report information
- Audit every reconciliation process

### Reconciliation Engine

- Record-level comparison
- Field-level comparison
- Match detection
- Mismatch detection
- Missing record detection
- Difference tracking

### Report Generation

- CSV Report
- Excel Report
- JSON Report

### Logging

- Application logging
- Database audit logging

---

# Technology Stack

| Category | Technology |
|----------|------------|
| Language | Python 3 |
| Database | MySQL |
| Data Processing | Pandas |
| Excel Support | OpenPyXL |
| File Formats | CSV, Excel, JSON |
| Logging | Python Logging |
| Architecture | Modular Python |
| Version Control | Git & GitHub |

---

# Project Architecture

```
                CSV / Excel Files
                        │
                        ▼
               Import Service
                        │
                        ▼
            Validation Service
                        │
                        ▼
             Database Manager
                        │
                        ▼
          Reconciliation Engine
                        │
                        ▼
             Comparison Results
                        │
        ┌───────────────┴───────────────┐
        ▼                               ▼
   Report Service                 Audit Logger
        ▼                               ▼
 CSV / Excel / JSON             Application Logs
```

---

# Project Structure

```text
reconiq/
│
├── data/
│   ├── input/
│   └── output/
│
├── logs/
│
├── sql/
│   ├── schema.sql
│   └── sample_data.sql
│
├── src/
│   ├── config/
│   ├── core/
│   ├── database/
│   ├── services/
│   └── utils/
│
├── tests/
│
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── main.py
```

---

# Workflow

```
Import Dataset
      │
      ▼
Validate Dataset
      │
      ▼
Store Source Information
      │
      ▼
Create Reconciliation Job
      │
      ▼
Compare Records
      │
      ▼
Generate Results
      │
      ▼
Save Database History
      │
      ▼
Generate Reports
      │
      ▼
Audit Logging
```

---

# Installation

## 1. Clone the Repository

```bash
git clone https://github.com/Rukhmai-Parshad/python-database-projects.git
```

---

## 2. Navigate to the Project

```bash
cd python-database-projects/reconiq
```

---

## 3. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Project Configuration

Open:

```
src/config/config.py
```

Update the database configuration.

```python
DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = "your_password"
DB_NAME = "reconiq_db"

```

Replace your_password with your local MySQL password before running the application.

---

# Database Setup

Create a new MySQL database.

```sql
CREATE DATABASE reconiq_db;
```

Execute the schema file.

```
sql/schema.sql
```

Optionally, insert sample data.

```
sql/sample_data.sql
```

---

# Input Dataset

Place your datasets inside:

```
data/input/
```

Example:

```
employees.csv

employees_updated.csv
```

The project currently supports:

- CSV
- Excel (.xlsx)

employees.pdf is included only to demonstrate unsupported file format handling during testing.

---

# Running the Project

Run the application from the project root.

```bash
python main.py
```

If your environment supports it, you can also run:

```bash
python main.py
```

---

# Project Execution Flow

During execution, ReconIQ performs the following steps:

1. Import datasets
2. Validate datasets
3. Save source information
4. Create reconciliation job
5. Compare records
6. Store comparison results
7. Update reconciliation summary
8. Generate reports
9. Save audit logs
10. Complete the reconciliation process

---

# Sample Console Output

```
============================================================
ReconIQ - Data Reconciliation Engine
============================================================

Summary
----------------------------------------
Matches        : 3
Mismatches     : 1
Missing in A   : 1
Missing in B   : 1
Execution Time : 0.33 sec

ReconIQ completed successfully.
```

---

# Generated Reports

After successful execution, ReconIQ automatically generates reconciliation reports.

Location:

```
data/output/
```

Generated files:

```
reconciliation_report.csv

reconciliation_report.xlsx

reconciliation_report.json
```

These reports contain:

- Matching records
- Mismatched records
- Missing records
- Field-level differences

---

# Database Records

Every reconciliation run stores information in MySQL.

The following information is saved:

- Imported sources
- Reconciliation jobs
- Comparison results
- Audit logs
- Generated reports

This allows complete reconciliation history and future auditing.

---

---

# Database Schema

ReconIQ uses a relational MySQL database to maintain reconciliation history and support auditing.

| Table | Purpose |
|-------|---------|
| `sources` | Stores imported dataset information |
| `records` | Stores imported dataset records |
| `reconciliation_jobs` | Stores reconciliation job metadata |
| `comparison_results` | Stores record-level comparison results |
| `audit_logs` | Stores reconciliation audit events |
| `reports` | Stores generated report metadata |

---

# Core Modules

## Import Service

Responsible for importing datasets.

Functions include:

- Import CSV files
- Import Excel files
- Automatic file type detection
- File existence validation

---

## Validation Service

Ensures datasets are valid before reconciliation.

Validation includes:

- Empty dataset check
- Required column validation
- Primary key validation
- Duplicate key detection
- Missing key validation

---

## Database Manager

Handles all database operations.

Responsibilities include:

- Store imported datasets
- Create reconciliation jobs
- Save comparison results
- Store generated reports
- Maintain audit history

---

## Reconciliation Engine

Core business logic of the application.

Responsibilities:

- Build lookup dictionaries
- Compare records
- Compare fields
- Detect matches
- Detect mismatches
- Detect missing records
- Generate reconciliation results

---

## Report Service

Generates reconciliation reports.

Supported formats:

- CSV
- Excel
- JSON

---

## Audit Logger

Maintains application execution logs.

Logs include:

- Application startup
- Dataset import
- Validation status
- Reconciliation progress
- Report generation
- Errors
- Completion status

---

# Design Principles

ReconIQ follows a modular architecture where each component has a single responsibility.

Key design principles:

- Modular architecture
- Separation of concerns
- Reusable services
- Database-driven workflow
- Structured reporting
- Maintainable codebase
- Clear folder organization

---

# Current Limitations

Current version supports:

- CSV files
- Excel files
- Console-based execution
- Single reconciliation job execution

---

# Future Improvements

Planned enhancements include:

- Command Line Interface (CLI)
- Interactive Dashboard
- REST API
- Web-based Interface
- PostgreSQL support
- Bulk reconciliation
- Parallel processing
- Email notifications
- PDF report generation
- Data quality scoring
- Rule-based reconciliation
- Scheduled reconciliation jobs

---

# Contributing

Contributions are welcome.

If you would like to improve ReconIQ:

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

# Project Highlights

- Modular Python Architecture
- MySQL Database Integration
- CSV and Excel Import
- Dataset Validation
- Record-Level Reconciliation
- Field-Level Difference Detection
- Audit Logging
- CSV, Excel, and JSON Report Generation
- Complete Reconciliation History
- Production-Oriented Project Structure

# License

This project is licensed under the MIT License.

See the `LICENSE` file for more information.

---

# Author

**Rukhmai Parshad**

GitHub: https://github.com/Rukhmai-Parshad

---

