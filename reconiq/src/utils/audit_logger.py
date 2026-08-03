from pathlib import Path
import logging


class AuditLogger:
    """
    Handles application logging for ReconIQ.
    """

    def __init__(
        self,
        log_file: str = "logs/reconiq.log"
    ) -> None:
        """
        Initialize the application logger.
        """

        log_path = Path(log_file)

        log_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.logger = logging.getLogger("ReconIQ")

        if not self.logger.handlers:

            self.logger.setLevel(logging.INFO)

            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)s | %(message)s"
            )

            file_handler = logging.FileHandler(
                log_path,
                encoding="utf-8"
            )

            file_handler.setFormatter(
                formatter
            )

            self.logger.addHandler(
                file_handler
            )

    def info(
        self,
        message: str
    ) -> None:
        """
        Log an informational message.
        """

        self.logger.info(message)

    def warning(
        self,
        message: str
    ) -> None:
        """
        Log a warning message.
        """

        self.logger.warning(message)

    def error(
        self,
        message: str
    ) -> None:
        """
        Log an error message.
        """

        self.logger.error(message)