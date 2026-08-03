import time

from src.config.config import (
    INPUT_FILE_A,
    INPUT_FILE_B,
    OUTPUT_DIRECTORY,
    KEY_COLUMN,
    EXPECTED_COLUMNS,
    SOURCE_TYPE,
    STATUS_COMPLETED
)

from src.database.database_manager import DatabaseManager
from src.services.import_service import ImportService
from src.validators.validation_service import ValidationService
from src.core.reconciliation_engine import ReconciliationEngine
from src.reports.report_service import ReportService
from src.utils.audit_logger import AuditLogger


def calculate_summary(
    results: list[dict]
) -> dict[str, int]:
    """
    Calculate reconciliation summary.
    """

    return {
        "matches": sum(
            result["status"] == "MATCH"
            for result in results
        ),
        "mismatches": sum(
            result["status"] == "MISMATCH"
            for result in results
        ),
        "missing_in_a": sum(
            result["status"] == "MISSING_IN_A"
            for result in results
        ),
        "missing_in_b": sum(
            result["status"] == "MISSING_IN_B"
            for result in results
        )
    }


def save_reports(
    report_service: ReportService,
    database: DatabaseManager,
    job_id: int,
    results: list[dict]
) -> None:
    """
    Generate reports and save report information.
    """

    reports = report_service.export_all(
        results,
        OUTPUT_DIRECTORY
    )

    for report_type, report_path in reports.items():

        database.save_report(
            job_id=job_id,
            report_name=f"{report_type.upper()} Report",
            report_type=report_type.upper(),
            report_path=report_path
        )


def main() -> None:
    """
    Execute the complete ReconIQ workflow.
    """

    logger = AuditLogger()

    database = None

    try:

        start_time = time.perf_counter()

        database = DatabaseManager()

        importer = ImportService()

        validator = ValidationService()

        engine = ReconciliationEngine()

        report_service = ReportService()

        logger.info(
            "ReconIQ started."
        )

        print("=" * 60)
        print("ReconIQ - Data Reconciliation Engine")
        print("=" * 60)

        # --------------------------------------------------
        # Import datasets
        # --------------------------------------------------

        dataset_a = importer.import_file(
            INPUT_FILE_A
        )

        dataset_b = importer.import_file(
            INPUT_FILE_B
        )

        logger.info(
            "Datasets imported successfully."
        )

        # --------------------------------------------------
        # Validate datasets
        # --------------------------------------------------

        validator.validate_dataframe(
            dataset_a,
            KEY_COLUMN,
            EXPECTED_COLUMNS
        )

        validator.validate_dataframe(
            dataset_b,
            KEY_COLUMN,
            EXPECTED_COLUMNS
        )

        logger.info(
            "Datasets validated successfully."
        )

        # --------------------------------------------------
        # Save source information
        # --------------------------------------------------

        source_a = database.add_source(
            source_name=INPUT_FILE_A.split("/")[-1],
            source_type=SOURCE_TYPE,
            file_path=INPUT_FILE_A,
            total_records=len(dataset_a)
        )

        source_b = database.add_source(
            source_name=INPUT_FILE_B.split("/")[-1],
            source_type=SOURCE_TYPE,
            file_path=INPUT_FILE_B,
            total_records=len(dataset_b)
        )

        # --------------------------------------------------
        # Create reconciliation job
        # --------------------------------------------------

        job_id = database.create_job(
            source_a,
            source_b
        )

        database.add_audit_log(
            job_id,
            "INFO",
            "Reconciliation job started."
        )

        logger.info(
            "Reconciliation job created."
        )

        # --------------------------------------------------
        # Run reconciliation
        # --------------------------------------------------

        results = engine.reconcile(
            dataset_a,
            dataset_b,
            KEY_COLUMN
        )

        logger.info(
            "Reconciliation completed."
        )

        # --------------------------------------------------
        # Save comparison results
        # --------------------------------------------------

        database.save_comparison_results(
            job_id,
            results
        )

        # --------------------------------------------------
        # Calculate summary
        # --------------------------------------------------

        summary = calculate_summary(
            results
        )

        end_time = time.perf_counter()

        duration_seconds = round(
            end_time - start_time,
            2
        )

        # --------------------------------------------------
        # Update reconciliation job
        # --------------------------------------------------

        database.update_job_summary(
            job_id=job_id,
            total_matches=summary["matches"],
            total_mismatches=summary["mismatches"],
            total_missing_in_source_a=summary["missing_in_a"],
            total_missing_in_source_b=summary["missing_in_b"],
            duration_seconds=duration_seconds,
            status=STATUS_COMPLETED
        )

        database.add_audit_log(
            job_id,
            "INFO",
            f"Reconciliation completed in {duration_seconds} seconds."
        )

        # --------------------------------------------------
        # Generate reports
        # --------------------------------------------------

        save_reports(
            report_service,
            database,
            job_id,
            results
        )

        logger.info(
            "Reports generated successfully."
        )

        database.add_audit_log(
            job_id,
            "INFO",
            "Reports generated successfully."
        )

        # --------------------------------------------------
        # Print summary
        # --------------------------------------------------

        print("\nSummary")
        print("-" * 40)
        print(f"Matches        : {summary['matches']}")
        print(f"Mismatches     : {summary['mismatches']}")
        print(f"Missing in A   : {summary['missing_in_a']}")
        print(f"Missing in B   : {summary['missing_in_b']}")
        print(f"Execution Time : {duration_seconds} sec")

        print("\nReconIQ completed successfully.")

        logger.info(
            "ReconIQ completed successfully."
        )

    except Exception as error:

        logger.error(
            str(error)
        )

        print(f"\nError: {error}")

    finally:

        if database is not None:
            database.close()


if __name__ == "__main__":
    main()