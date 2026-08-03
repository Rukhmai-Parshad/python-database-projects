from src.core.reconciliation_engine import ReconciliationEngine
from src.services.import_service import ImportService


def main() -> None:

    importer = ImportService()
    engine = ReconciliationEngine()

    dataframe = importer.import_csv(
        "data/input/employees.csv"
    )

    lookup = engine.build_lookup(
        dataframe,
        "EmployeeID"
    )

    print(lookup)
    print(type(lookup))
    print(len(lookup))

    # -----------------------------------------
    # Test compare_fields()
    # -----------------------------------------

    record_a = {
        "EmployeeID": "EMP001",
        "Name": "Aman",
        "Department": "HR",
        "Salary": 50000
    }

    record_b = {
        "EmployeeID": "EMP001",
        "Name": "Aman",
        "Department": "HR",
        "Salary": 55000
    }

    result = engine.compare_fields(
        record_a,
        record_b
    )

    print(result)

    print("\n" + "=" * 60)
    print("Testing compare_record()")
    print("=" * 60)

    result = engine.compare_record(
        "EMP001",
        record_a,
        record_b
    )

    print(result)  


    df1 = importer.import_csv(
        "data/input/employees.csv"
    )

    df2 = importer.import_csv(
        "data/input/employees_updated.csv"
    )

    results = engine.reconcile(
        df1,
        df2,
        "EmployeeID"
    )

    for result in results:
        print(result)  

if __name__ == "__main__":
    main()