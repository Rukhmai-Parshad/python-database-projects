from pathlib import Path

import pandas as pd
from pandas import DataFrame


class ImportService:
    """
    Handles importing datasets into ReconIQ.
    """

    def import_csv(
        self,
        file_path: str
    ) -> DataFrame:
        """
        Import a CSV file and return a DataFrame.
        """

        try:
            dataframe = pd.read_csv(
                file_path,
                encoding="utf-8"
            )

            return dataframe

        except Exception as error:
            raise RuntimeError(
                f"Failed to import CSV file: {file_path}"
            ) from error

    def import_excel(
        self,
        file_path: str
    ) -> DataFrame:
        """
        Import an Excel file and return a DataFrame.
        """

        try:
            dataframe = pd.read_excel(
                file_path,
                engine="openpyxl"
            )

            return dataframe

        except Exception as error:
            raise RuntimeError(
                f"Failed to import Excel file: {file_path}"
            ) from error

    def import_file(
        self,
        file_path: str
    ) -> DataFrame:
        """
        Import a supported file and return a DataFrame.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        extension = path.suffix.lower()

        if extension == ".csv":
            return self.import_csv(file_path)

        if extension in (".xlsx", ".xls"):
            return self.import_excel(file_path)

        raise ValueError(
            f"Unsupported file format: {extension}"
        )