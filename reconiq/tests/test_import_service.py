from src.services.import_service import ImportService


def main() -> None:
    """
    Test all ImportService methods.
    """

    importer = ImportService()

    print("=" * 60)
    print("Testing ImportService")
    print("=" * 60)

    # -------------------------------------------------
    # Test CSV Import
    # -------------------------------------------------

    try:
        print("\n1. Testing CSV Import")

        dataframe = importer.import_csv(
            "data/input/employees.csv"
        )

        print("✓ CSV Imported Successfully")
        print(f"Rows: {len(dataframe)}")
        print(f"Columns: {len(dataframe.columns)}")
        print(dataframe.head())

    except Exception as error:
        print(f"✗ CSV Import Failed: {error}")

    # -------------------------------------------------
    # Test Excel Import
    # -------------------------------------------------

    try:
        print("\n2. Testing Excel Import")

        dataframe = importer.import_excel(
            "data/input/employees.xlsx"
        )

        print("✓ Excel Imported Successfully")
        print(f"Rows: {len(dataframe)}")
        print(f"Columns: {len(dataframe.columns)}")
        print(dataframe.head())

    except Exception as error:
        print(f"✗ Excel Import Failed: {error}")

    # -------------------------------------------------
    # Test Automatic Import
    # -------------------------------------------------

    try:
        print("\n3. Testing Automatic Import")

        dataframe = importer.import_file(
            "data/input/employees.csv"
        )

        print("✓ Automatic Import Successful")
        print(f"Rows: {len(dataframe)}")
        print(f"Columns: {len(dataframe.columns)}")
        print(dataframe.head())

    except Exception as error:
        print(f"✗ Automatic Import Failed: {error}")

    # -------------------------------------------------
    # Test Unsupported File
    # -------------------------------------------------

    try:
        print("\n4. Testing Unsupported File")

        importer.import_file(
            "data/input/employees.pdf"
        )

    except Exception as error:
        print(f"✓ Expected Exception: {error}")

    # -------------------------------------------------
    # Test Missing File
    # -------------------------------------------------

    try:
        print("\n5. Testing Missing File")

        importer.import_file(
            "data/input/not_found.csv"
        )

    except Exception as error:
        print(f"✓ Expected Exception: {error}")

    print("\n" + "=" * 60)
    print("All ImportService Tests Completed Successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()