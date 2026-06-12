import pandas as pd


class InventoryAgent:

    def reconcile(
        self,
        stock,
        physical,
        movement
    ):

        exceptions = []

        for _, item in stock.iterrows():

            sku = item["SKU"]

            physical_row = (
                physical[
                    physical["SKU"] == sku
                ]
            )

            if physical_row.empty:
                exceptions.append({
                    "id": sku,
                    "issue":
                    "No Physical Count"
                })
                continue

            physical_qty = (
                physical_row.iloc[0]
                ["Physical_Qty"]
            )

            moves = (
                movement[
                    movement["SKU"] == sku
                ]
            )

            net = 0

            for _, m in moves.iterrows():

                if m["Type"] == "IN":
                    net += m["Qty"]

                else:
                    net -= m["Qty"]

            expected = (
                physical_qty
                + net
            )

            system_qty = (
                item["System_Qty"]
            )

            if expected != system_qty:

                exceptions.append({

                    "id": sku,

                    "issue":
                    "Inventory Mismatch",

                    "expected":
                    expected,

                    "actual":
                    system_qty,

                    "difference":
                    abs(
                        expected
                        -
                        system_qty
                    )
                })

        return exceptions