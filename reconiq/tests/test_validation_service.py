import pandas as pd

from src.validators.validation_service import ValidationService


def main() -> None:
    """
    Test all ValidationService methods.
    """

    validator = ValidationService()

    expected_columns = [
        "EmployeeID",
        "Name",
        "Department",
        "Salary"
    ]

    print("=" * 60)
    print("Testing ValidationService")
    print("=" * 60)

    # -------------------------------------------------
    # Valid Dataset
    # -------------------------------------------------

    valid_dataframe = pd.DataFrame(
        {

            
            "EmployeeID": [
                "EMP001",
                "EMP002",
                "EMP003"
            ],
            "Name": [
                "Aman",
                "Riya",
                "Rahul"
            ],
            "Department": [
                "HR",
                "IT",
                "Finance"
            ],
            "Salary": [
                50000,
                60000,
                70000
            ]
        }
    )

    try:

        print("\n1. Testing Valid Dataset")

        validator.validate_dataframe(
            valid_dataframe,
            "EmployeeID",
            expected_columns
        )

        print("✓ Validation Passed")

    except Exception as error:

        print(f"✗ Validation Failed: {error}")

    # -------------------------------------------------
    # Empty DataFrame
    # -------------------------------------------------

    empty_dataframe = pd.DataFrame()

    try:

        print("\n2. Testing Empty Dataset")

        validator.validate_empty_dataframe(
            empty_dataframe
        )

    except Exception as error:

        print(f"✓ Expected Exception: {error}")

    # -------------------------------------------------
    # Missing Primary Key
    # -------------------------------------------------

    missing_key_dataframe = valid_dataframe.copy()

    missing_key_dataframe.loc[
        1,
        "EmployeeID"
    ] = None

    try:

        print("\n3. Testing Missing Primary Key")

        validator.validate_missing_key(
            missing_key_dataframe,
            "EmployeeID"
        )

    except Exception as error:

        print(f"✓ Expected Exception: {error}")

    # -------------------------------------------------
    # Duplicate Primary Key
    # -------------------------------------------------

    duplicate_dataframe = valid_dataframe.copy()

    duplicate_dataframe.loc[
        2,
        "EmployeeID"
    ] = "EMP001"

    try:

        print("\n4. Testing Duplicate Primary Key")

        validator.validate_duplicate_keys(
            duplicate_dataframe,
            "EmployeeID"
        )

    except Exception as error:

        print(f"✓ Expected Exception: {error}")

    # -------------------------------------------------
    # Wrong Column Names
    # -------------------------------------------------

    wrong_columns_dataframe = valid_dataframe.copy()

    wrong_columns_dataframe.columns = [
        "ID",
        "EmployeeName",
        "Dept",
        "Income"
    ]

    try:

        print("\n5. Testing Wrong Column Names")

        validator.validate_column_names(
            wrong_columns_dataframe,
            expected_columns
        )

    except Exception as error:

        print(f"✓ Expected Exception: {error}")

    print("\n" + "=" * 60)
    print("ValidationService Testing Completed")
    print("=" * 60)


if __name__ == "__main__":
    main()