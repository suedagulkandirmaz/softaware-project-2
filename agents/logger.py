from datetime import datetime


class AuditLogger:

    @staticmethod
    def log(message):

        with open(
            "logs/audit.log",
            "a"
        ) as f:

            f.write(
                f"{datetime.now()} | {message}\n"
            )