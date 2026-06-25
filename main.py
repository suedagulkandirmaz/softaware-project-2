from agents.ai_risk_agent import (
    AIRiskAgent
)



from agents.extraction_agent import (
    ExtractionAgent
)

from agents.financial_agent import (
    FinancialAgent
)

from agents.inventory_agent import (
    InventoryAgent
)

from agents.risk_agent import (
    RiskAgent
)

from agents.report_agent import (
    ReportAgent
)


extractor = ExtractionAgent()

risk = RiskAgent()

all_exceptions = []


financial = (
    extractor
    .load_financial_data()
)

financial_agent = (
    FinancialAgent()
)

financial_results = (
    financial_agent.reconcile(
        financial["erp"],
        financial["invoice"],
        financial["bank"]
    )
)

all_exceptions.extend(
    financial_results
)


inventory = (
    extractor
    .load_inventory_data()
)

inventory_agent = (
    InventoryAgent()
)

inventory_results = (
    inventory_agent.reconcile(
        inventory["stock"],
        inventory["physical"],
        inventory["movement"]
    )
)

all_exceptions.extend(
    inventory_results
)


scored = (
    risk.score(
        all_exceptions
    )
)
ai = AIRiskAgent()

final_results = []

for e in scored:

    evaluated = (
        ai.evaluate(
            e
        )
    )

    final_results.append(
        evaluated
    )
    
ReportAgent().generate(
    final_results
)

print(
    final_results
)