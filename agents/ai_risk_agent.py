import json


class AIRiskAgent:

    def __init__(self):

        with open(
            "knowledge/audit_history.json",
            "r"
        ) as f:

            self.history = (
                json.load(f)
            )


    def evaluate(
        self,
        exception
    ):

        issue = (
            exception["issue"]
            .lower()
        )

        for record in self.history:

            pattern = (
                record["pattern"]
                .lower()
            )

            if pattern in issue:

                exception[
                    "ai_risk"
                ] = (
                    record[
                        "decision"
                    ]
                )

                exception[
                    "ai_reason"
                ] = (
                    record[
                        "reason"
                    ]
                )

                exception[
                    "false_alarm"
                ] = False

                return exception


        # If no match found
        exception[
            "ai_risk"
        ] = "REVIEW"

        exception[
            "ai_reason"
        ] = (
            "Pattern not found in audit history. Human validation required."
        )

        exception[
            "false_alarm"
        ] = None

        return exception