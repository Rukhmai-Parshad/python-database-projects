from src.core.reconciliation_engine import ReconciliationEngine
from src.reports.report_service import ReportService
from src.services.import_service import ImportService


def main() -> None:

    importer = ImportService()
    engine = ReconciliationEngine()
    report_service = ReportService()

    print("=" * 60)
    print("Testing ReportService")
    print("=" * 60)

    dataframe_a = importer.import_csv(
        "data/input/employees.csv"
    )

    dataframe_b = importer.import_csv(
        "data/input/employees_updated.csv"
    )

    results = engine.reconcile(
        dataframe_a,
        dataframe_b,
        "EmployeeID"
    )

    print("\nReconciliation Completed.")
    print(f"Total Records : {len(results)}")

    print("\nGenerating Reports...")

    generated_reports = report_service.export_all(
        results,
        "data/output"
    )

    print("\nReports Generated Successfully.\n")

    for report_type, report_path in generated_reports.items():

        print(
            f"{report_type.upper():<10}: {report_path}"
        )

    print("\n" + "=" * 60)
    print("ReportService Testing Completed")
    print("=" * 60)


if __name__ == "__main__":
    main()