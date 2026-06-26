class RiskAgent:

    def score(
        self,
        exceptions
    ):

        scored = []

        for e in exceptions:

            issue = (
                e["issue"]
            )

            risk = "LOW"

            if (
                "Duplicate"
                in issue
            ):
                risk = "HIGH"

            elif (
                "Missing"
                in issue
            ):
                risk = "HIGH"

            elif (
                "Mismatch"
                in issue
            ):
                risk = "MEDIUM"

            e["risk"] = risk

            scored.append(e)

        return scored