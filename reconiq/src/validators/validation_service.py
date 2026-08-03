from pandas import DataFrame


class ValidationService:
    """
    Validates imported datasets before reconciliation.
    """

    def validate_empty_dataframe(
        self,
        dataframe: DataFrame
    ) -> None:
        """
        Validate that the DataFrame is not empty.
        """

        if dataframe.empty:
            raise ValueError(
                "The dataset is empty."
            )

    def validate_key_column(
        self,
        dataframe: DataFrame,
        key_column: str
    ) -> None:
        """
        Validate that the primary key column exists.
        """

        if key_column not in dataframe.columns:
            raise ValueError(
                f"Primary key column '{key_column}' does not exist."
            )
            
    def validate_missing_key(
        self,
        dataframe: DataFrame,
        key_column: str
    ) -> None:
        """
        Validate that the primary key column has no missing values.
        """

        missing_count = dataframe[key_column].isnull().sum()

        if missing_count > 0:
            raise ValueError(
                f"'{key_column}' contains {missing_count} missing value(s)."
            )

    def validate_duplicate_keys(
        self,
        dataframe: DataFrame,
        key_column: str
    ) -> None:
        """
        Validate that the primary key column contains unique values.
        """

        duplicate_rows = dataframe[
            dataframe[key_column].duplicated(keep=False)
        ]

        if not duplicate_rows.empty:

            duplicate_keys = (
                duplicate_rows[key_column]
                .astype(str)
                .head(5)
                .tolist()
            )

            raise ValueError(
                f"Duplicate values found in '{key_column}'. "
                f"Examples: {duplicate_keys}"
            )

    def validate_column_names(
        self,
        dataframe: DataFrame,
        expected_columns: list[str]
    ) -> None:
        """
        Validate dataset columns.
        """

        actual_columns = dataframe.columns.tolist()

        missing_columns = [
            column
            for column in expected_columns
            if column not in actual_columns
        ]

        extra_columns = [
            column
            for column in actual_columns
            if column not in expected_columns
        ]

        if missing_columns or extra_columns:

            message = []

            if missing_columns:
                message.append(
                    f"Missing columns: {missing_columns}"
                )

            if extra_columns:
                message.append(
                    f"Unexpected columns: {extra_columns}"
                )

            raise ValueError(
                " | ".join(message)
            )

    def validate_dataframe(
        self,
        dataframe: DataFrame,
        key_column: str,
        expected_columns: list[str]
    ) -> None:
        """
        Run all validations.
        """

        self.validate_empty_dataframe(
            dataframe
        )

        self.validate_key_column(
            dataframe,
            key_column
        )

        self.validate_column_names(
            dataframe,
            expected_columns
        )

        self.validate_missing_key(
            dataframe,
            key_column
        )

        self.validate_duplicate_keys(
            dataframe,
            key_column
        )