import pandas as pd


class ExtractionAgent:

    def load_financial_data(self):

        erp = pd.read_json("data/erp_ledger.json")

        invoice = pd.read_json(
            "data/invoices.json"
        )

        bank = pd.read_csv(
            "data/bank_statement.csv"
        )

        return {
            "erp": erp,
            "invoice": invoice,
            "bank": bank
        }


    def load_inventory_data(self):

        stock = pd.read_json(
            "data/stock_system.json"
        )

        physical = pd.read_csv(
            "data/physical_counts.csv"
        )

        movement = pd.read_csv(
            "data/movement_log.csv"
        )

        return {
            "stock": stock,
            "physical": physical,
            "movement": movement
        }