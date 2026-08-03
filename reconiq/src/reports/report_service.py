from pathlib import Path
from typing import Any

import pandas as pd


class ReportService:
    """
    Generates reconciliation reports in different formats.
    """

    def prepare_dataframe(
        self,
        results: list[dict[str, Any]]
    ) -> pd.DataFrame:
        """
        Convert reconciliation results into a DataFrame.
        """

        return pd.DataFrame(results)

    def export_csv(
        self,
        results: list[dict[str, Any]],
        output_path: str | Path
    ) -> str:
        """
        Export reconciliation results to a CSV file.
        """

        dataframe = self.prepare_dataframe(results)

        path = Path(output_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        try:
            dataframe.to_csv(
                path,
                index=False
            )

            return str(path)

        except Exception:
            raise

    def export_excel(
        self,
        results: list[dict[str, Any]],
        output_path: str | Path
    ) -> str:
        """
        Export reconciliation results to an Excel file.
        """

        dataframe = self.prepare_dataframe(results)

        path = Path(output_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        try:
            dataframe.to_excel(
                path,
                index=False
            )

            return str(path)

        except Exception:
            raise

    def export_json(
        self,
        results: list[dict[str, Any]],
        output_path: str | Path
    ) -> str:
        """
        Export reconciliation results to a JSON file.
        """

        dataframe = self.prepare_dataframe(results)

        path = Path(output_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        try:
            dataframe.to_json(
                path,
                orient="records",
                indent=4
            )

            return str(path)

        except Exception:
            raise

    def export_all(
        self,
        results: list[dict[str, Any]],
        output_directory: str | Path
    ) -> dict[str, str]:
        """
        Export reconciliation results in all supported formats.
        """

        output_directory = Path(output_directory)

        output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        csv_file = self.export_csv(
            results,
            output_directory / "reconciliation_report.csv"
        )

        excel_file = self.export_excel(
            results,
            output_directory / "reconciliation_report.xlsx"
        )

        json_file = self.export_json(
            results,
            output_directory / "reconciliation_report.json"
        )

        return {
            "csv": csv_file,
            "excel": excel_file,
            "json": json_file
        }