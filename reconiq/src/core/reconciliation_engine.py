from typing import Any

from pandas import DataFrame


class ReconciliationEngine:
    """
    Compares two datasets and identifies matches,
    mismatches, and missing records.
    """

    MATCH = "MATCH"
    MISMATCH = "MISMATCH"
    MISSING_IN_A = "MISSING_IN_A"
    MISSING_IN_B = "MISSING_IN_B"

    def build_lookup(
        self,
        dataframe: DataFrame,
        key_column: str
    ) -> dict[str, dict[str, Any]]:
        """
        Build a lookup dictionary using the primary key.
        """

        lookup = {}

        for _, row in dataframe.iterrows():

            record_key = str(row[key_column])

            lookup[record_key] = row.to_dict()

        return lookup

    def compare_fields(
        self,
        record_a: dict[str, Any],
        record_b: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Compare two records field by field.
        """

        matched_fields = 0
        mismatched_fields = 0

        differences = {}

        for column in record_a:

            value_a = record_a[column]
            value_b = record_b[column]

            if value_a == value_b:

                matched_fields += 1

            else:

                mismatched_fields += 1

                differences[column] = {
                    "source_a": value_a,
                    "source_b": value_b
                }

        return {
            "matched_fields": matched_fields,
            "mismatched_fields": mismatched_fields,
            "differences": differences
        }

    def compare_record(
        self,
        record_key: str,
        record_a: dict[str, Any],
        record_b: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Compare two records and return the reconciliation result.
        """

        comparison = self.compare_fields(
            record_a,
            record_b
        )

        status = (
            self.MATCH
            if comparison["mismatched_fields"] == 0
            else self.MISMATCH
        )

        return {
            "record_key": record_key,
            "status": status,
            "matched_fields": comparison["matched_fields"],
            "mismatched_fields": comparison["mismatched_fields"],
            "differences": comparison["differences"]
        }

    def create_missing_record(
        self,
        record_key: str,
        status: str
    ) -> dict[str, Any]:
        """
        Create a reconciliation result for a missing record.
        """

        return {
            "record_key": record_key,
            "status": status,
            "matched_fields": 0,
            "mismatched_fields": 0,
            "differences": {}
        }

    def reconcile(
        self,
        dataframe_a: DataFrame,
        dataframe_b: DataFrame,
        key_column: str
    ) -> list[dict[str, Any]]:
        """
        Compare two datasets and return reconciliation results.
        """

        lookup_a = self.build_lookup(
            dataframe_a,
            key_column
        )

        lookup_b = self.build_lookup(
            dataframe_b,
            key_column
        )

        results = []

        all_keys = sorted(
            set(lookup_a.keys()) | set(lookup_b.keys())
        )

        for record_key in all_keys:

            if (
                record_key in lookup_a
                and
                record_key in lookup_b
            ):

                result = self.compare_record(
                    record_key,
                    lookup_a[record_key],
                    lookup_b[record_key]
                )

            elif record_key in lookup_a:

                result = self.create_missing_record(
                    record_key,
                    self.MISSING_IN_B
                )

            else:

                result = self.create_missing_record(
                    record_key,
                    self.MISSING_IN_A
                )

            results.append(result)

        return results