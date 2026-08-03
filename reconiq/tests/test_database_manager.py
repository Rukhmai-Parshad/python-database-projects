from src.database.database_manager import DatabaseManager
import pandas as pd


def main():

    db = DatabaseManager()

    try:

        print("=" * 60)
        print("Testing DatabaseManager")
        print("=" * 60)

        # -------------------------------------------------
        # 1. Add Source
        # -------------------------------------------------

        print("\n1. Testing add_source()")

        source_id = db.add_source(
            source_name="employees.csv",
            source_type="CSV",
            file_path="data/input/employees.csv",
            total_records=3
        )

        print(f"Source Added Successfully.")
        print(f"Source ID : {source_id}")

        # -------------------------------------------------
        # 2. Get Source
        # -------------------------------------------------

        print("\n2. Testing get_source_by_id()")

        source = db.get_source_by_id(source_id)

        print("Source Found:")
        print(source)

        # -------------------------------------------------
        # 3. Add Records
        # -------------------------------------------------

        print("\n3. Testing add_records()")

        dataframe = pd.DataFrame(
            {
                "EmployeeID": ["EMP001", "EMP002", "EMP003"],
                "Name": ["Aman", "Riya", "Rahul"],
                "Salary": [50000, 65000, 70000]
            }
        )

        inserted = db.add_records(
            source_id=source_id,
            dataframe=dataframe,
            key_column="EmployeeID"
        )

        print(f"{inserted} Records Inserted Successfully.")

        # -------------------------------------------------
        # 4. Create Job
        # -------------------------------------------------

        print("\n4. Testing create_job()")

        job_id = db.create_job(
            source_a=source_id,
            source_b=source_id
        )

        print(f"Job Created Successfully.")
        print(f"Job ID : {job_id}")

        # -------------------------------------------------
        # 5. Update Job
        # -------------------------------------------------

        print("\n5. Testing update_job_summary()")

        rows = db.update_job_summary(
            job_id=job_id,
            total_matches=2,
            total_mismatches=1,
            total_missing_in_source_a=0,
            total_missing_in_source_b=0,
            duration_seconds=2,
            status="COMPLETED"
        )

        print(f"{rows} Job Updated.")

        # -------------------------------------------------
        # 6. Save Comparison Results
        # -------------------------------------------------

        print("\n6. Testing save_comparison_results()")

        results = [

            {
                "record_key": "EMP001",
                "status": "MATCH",
                "matched_fields": 3,
                "mismatched_fields": 0,
                "differences": {}
            },

            {
                "record_key": "EMP002",
                "status": "MISMATCH",
                "matched_fields": 2,
                "mismatched_fields": 1,
                "differences": {
                    "Salary": {
                        "source_a": 50000,
                        "source_b": 55000
                    }
                }
            }

        ]

        count = db.save_comparison_results(
            job_id=job_id,
            results=results
        )

        print(f"{count} Comparison Results Saved.")

        # -------------------------------------------------
        # 7. Audit Log
        # -------------------------------------------------

        print("\n7. Testing add_audit_log()")

        log_id = db.add_audit_log(
            job_id=job_id,
            log_level="INFO",
            message="DatabaseManager testing completed."
        )

        print(f"Audit Log Saved : {log_id}")

        # -------------------------------------------------
        # 8. Report
        # -------------------------------------------------

        print("\n8. Testing save_report()")

        report_id = db.save_report(
            job_id=job_id,
            report_name="Test_Report.xlsx",
            report_type="EXCEL",
            report_path="reports/Test_Report.xlsx"
        )

        print(f"Report Saved : {report_id}")

        print("\n" + "=" * 60)
        print("ALL TESTS PASSED SUCCESSFULLY")
        print("=" * 60)

    except Exception as e:

        print("\nTEST FAILED")
        print(e)

    finally:

        db.close()


if __name__ == "__main__":
    main()