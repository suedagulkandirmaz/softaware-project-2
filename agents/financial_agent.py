class FinancialAgent:

    def reconcile(
        self,
        erp,
        invoice,
        bank
    ):

        exceptions = []

        for _, row in erp.iterrows():

            tx = row["Transaction_ID"]

            inv = invoice[
                invoice["Transaction_ID"]
                == tx
            ]

            bk = bank[
                bank["Transaction_ID"]
                == tx
            ]

            if inv.empty:
                exceptions.append({
                    "id": tx,
                    "issue":
                    "Missing Invoice"
                })

                continue

            if row["Amount"] != (
                inv.iloc[0]["Amount"]
            ):
                exceptions.append({
                    "id": tx,
                    "issue":
                    "ERP != Invoice"
                })

            if len(bk) > 1:
                exceptions.append({
                    "id": tx,
                    "issue":
                    "Duplicate Payment"
                })
                from agents.logger import (
    AuditLogger
)
                AuditLogger.log(
    f"Checking {tx}"
)
                AuditLogger.log(
    f"Duplicate payment detected {tx}"
)

        return exceptions