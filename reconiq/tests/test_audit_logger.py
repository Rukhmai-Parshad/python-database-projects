from src.utils.audit_logger import AuditLogger


def main() -> None:

    logger = AuditLogger()

    print("=" * 60)
    print("Testing Audit Logger")
    print("=" * 60)

    logger.info(
        "Application started."
    )

    logger.info(
        "Employees dataset imported successfully."
    )

    logger.warning(
        "Salary mismatch detected."
    )

    logger.error(
        "Report generation failed."
    )

    print("Logs written successfully.")

    print("=" * 60)
    print("Audit Logger Testing Completed")
    print("=" * 60)


if __name__ == "__main__":
    main()