import json
from typing import Any

from pandas import DataFrame

from src.database.connection import get_connection


class DatabaseManager:
    """
    Handles all database operations for ReconIQ.
    """

    def __init__(self) -> None:
        """
        Initialize database connection and cursor.
        """
        self.connection = get_connection()
        self.cursor = self.connection.cursor()


    # ---------- Sources ----------
    def add_source(
        self,
        source_name: str,
        source_type: str,
        file_path: str,
        total_records: int
    ) -> int:
        """
        Insert a new data source into the database.
        """

        query = """
        INSERT INTO sources
        (
            source_name,
            source_type,
            file_path,
            total_records
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s
        )
        """

        values = (
            source_name,
            source_type,
            file_path,
            total_records
        )

        try:
            self.cursor.execute(query, values)
            self.connection.commit()

            return self.cursor.lastrowid

        except Exception:
            self.connection.rollback()
            raise


    def get_source_by_id(
        self,
        source_id: int
    ) -> tuple[Any, ...] | None:
        """
        Retrieve a source by its ID.
        """

        query = """
        SELECT *
        FROM sources
        WHERE source_id = %s
        """

        try:
            self.cursor.execute(query, (source_id,))
            return self.cursor.fetchone()

        except Exception:
            raise


    # ---------- Records ----------
    def add_records(
        self,
        source_id: int,
        dataframe: DataFrame,
        key_column: str
    ) -> int:
        """
        Insert all records of a dataset into the records table.
        """

        query = """
        INSERT INTO records
        (
            source_id,
            record_key,
            record_data
        )
        VALUES
        (
            %s,
            %s,
            %s
        )
        """

        values: list[tuple] = []

        for _, row in dataframe.iterrows():

            record_key = str(row[key_column])

            record_data = json.dumps(
                row.to_dict(),
                default=str
            )

            values.append(
                (
                    source_id,
                    record_key,
                    record_data
                )
            )

        try:
            self.cursor.executemany(query, values)
            self.connection.commit()

            return len(values)

        except Exception:
            self.connection.rollback()
            raise    


    # ---------- Jobs ----------
    def create_job(
        self,
        source_a: int,
        source_b: int
    ) -> int:
        """
        Create a new reconciliation job.
        """

        query = """
        INSERT INTO reconciliation_jobs
        (
            source_a,
            source_b
        )
        VALUES
        (
            %s,
            %s
        )
        """

        values = (
            source_a,
            source_b
        )

        try:
            self.cursor.execute(query, values)
            self.connection.commit()

            return self.cursor.lastrowid

        except Exception:
            self.connection.rollback()
            raise
            

    def update_job_summary(
        self,
        job_id: int,
        total_matches: int,
        total_mismatches: int,
        total_missing_in_source_a: int,
        total_missing_in_source_b: int,
        duration_seconds: int,
        status: str
    ) -> int:
        """
        Update reconciliation job summary after comparison.
        """

        query = """
        UPDATE reconciliation_jobs
        SET
            completed_at = CURRENT_TIMESTAMP,
            total_matches = %s,
            total_mismatches = %s,
            total_missing_in_source_a = %s,
            total_missing_in_source_b = %s,
            duration_seconds = %s,
            status = %s
        WHERE job_id = %s
        """

        values = (
            total_matches,
            total_mismatches,
            total_missing_in_source_a,
            total_missing_in_source_b,
            duration_seconds,
            status,
            job_id
        )

        try:
            self.cursor.execute(query, values)
            self.connection.commit()

            return self.cursor.rowcount

        except Exception:
            self.connection.rollback()
            raise


    # ---------- Comparison Results ----------
    def save_comparison_results(
        self,
        job_id: int,
        results: list[dict]
    ) -> int:
        """
        Save comparison results for a reconciliation job.
        """

        query = """
        INSERT INTO comparison_results
        (
            job_id,
            record_key,
            status,
            matched_fields,
            mismatched_fields,
            differences
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s
        )
        """

        values: list[tuple] = []

        for result in results:
            values.append(
                (
                    job_id,
                    result["record_key"],
                    result["status"],
                    result["matched_fields"],
                    result["mismatched_fields"],
                    json.dumps(result["differences"])
                )
            )

        try:
            self.cursor.executemany(query, values)
            self.connection.commit()

            return len(values)

        except Exception:
            self.connection.rollback()
            raise


    # ---------- Audit Logs ----------
    def add_audit_log(
        self,
        job_id: int,
        log_level: str,
        message: str
    ) -> int:
        """
        Save an audit log entry.
        """

        query = """
        INSERT INTO audit_logs
        (
            job_id,
            log_level,
            message
        )
        VALUES
        (
            %s,
            %s,
            %s
        )
        """

        values = (
            job_id,
            log_level,
            message
        )

        try:
            self.cursor.execute(query, values)
            self.connection.commit()

            return self.cursor.lastrowid

        except Exception:
            self.connection.rollback()
            raise


    # ---------- Reports ----------
    def save_report(
        self,
        job_id: int,
        report_name: str,
        report_type: str,
        report_path: str
    ) -> int:
        """
        Save generated report information.
        """

        query = """
        INSERT INTO reports
        (
            job_id,
            report_name,
            report_type,
            report_path
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s
        )
        """

        values = (
            job_id,
            report_name,
            report_type,
            report_path
        )

        try:
            self.cursor.execute(query, values)
            self.connection.commit()

            return self.cursor.lastrowid

        except Exception:
            self.connection.rollback()
            raise


    def close(self) -> None:
        """
        Close the database cursor and connection.
        """

        self.cursor.close()

        self.connection.close()