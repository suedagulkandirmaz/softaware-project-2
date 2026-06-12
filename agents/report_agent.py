from datetime import datetime


class ReportAgent:

    def generate(
        self,
        exceptions
    ):

        report = []

        report.append(
            "# Audit Exception Report\n"
        )

        report.append(
            f"Generated: {datetime.now()}\n\n"
        )

        for e in exceptions:

            report.append(
                f"## {e['id']}\n"
            )

            report.append(
                f"Issue: {e['issue']}\n"
            )

            report.append(
                f"Risk: {e['risk']}\n"
            )

            if (
                "expected"
                in e
            ):
                report.append(
                    f"Expected: {e['expected']}\n"
                )

            if (
                "actual"
                in e
            ):
                report.append(
                    f"Actual: {e['actual']}\n"
                )

            report.append(
                "\n---\n"
            )

            with open(
            "reports/Audit_Exception_Report.md",
             "w",
                encoding="utf-8"
            ) as f:

             f.write(
                "\n".join(
                    report
                )
            )

        print(
            "\nReport generated."
        )