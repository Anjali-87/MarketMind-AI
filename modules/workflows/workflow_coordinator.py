
from modules.agents.product_agent import get_product_recommendation
from modules.agents.customer_support_agent import run_customer_support
from modules.agents.agent_orchestrator import run_marketmind_agents

from modules.audit.review_queue import add_to_review_queue
from modules.audit.audit_logger import log_workflow


def record_exception(workflow, reason, details=None):
    """Send exceptions to the review queue and audit log."""

    add_to_review_queue(
        workflow=workflow,
        reason=reason,
        details=details or {},
        priority="High"
    )

    log_workflow(
        workflow=workflow,
        inputs=details or {},
        outputs={"exception": reason},
        human_review_required=True,
        warnings=[reason]
    )


def run_coordinator():

    print("\n" + "=" * 60)
    print("MARKETMIND AI - MULTI-AGENT WORKFLOW COORDINATOR")
    print("=" * 60)

    print("\nSelect the task:")
    print("1. Product Discovery and Comparison")
    print("2. Demand Forecasting and Inventory")
    print("3. Order Management and Customer Support")

    choice = input("\nEnter choice (1-3): ").strip()

    workflow = "Unknown Workflow"
    inputs = {}
    result = None

    try:

        # -----------------------------------------
        # AGENT A: PRODUCT DISCOVERY
        # -----------------------------------------

        if choice == "1":

            workflow = "Product Discovery and Comparison"

            print("\nROUTING TO PRODUCT DISCOVERY AGENT")

            keyword = input("Product keyword: ").strip()
            max_price_input = input(
                "Maximum price (Enter to skip): "
            ).strip()
            min_rating_input = input(
                "Minimum rating (Enter to skip): "
            ).strip()

            inputs = {
                "keyword": keyword,
                "max_price": max_price_input,
                "min_rating": min_rating_input
            }

            result = get_product_recommendation(
                keyword=keyword or None,
                max_price=(
                    float(max_price_input)
                    if max_price_input else None
                ),
                min_rating=(
                    float(min_rating_input)
                    if min_rating_input else None
                )
            )

            print("\nPRODUCT DISCOVERY RESULTS")
            print("-" * 50)

            print("Status:", result["status"])
            print("Data source:", result["data_source"])

            if result["recommendation"]:
                print("\nRecommended product:")
                print(result["recommendation"])

                print("\nOther matching products:")
                print(result["products"].to_string(index=False))
            else:
                print("No matching products.")

            log_workflow(
                workflow=workflow,
                inputs=inputs,
                outputs=result,
                human_review_required=False,
                warnings=["Product catalogue contains demonstration data."]
            )

        # -----------------------------------------
        # AGENT B: DEMAND AND INVENTORY
        # -----------------------------------------

        elif choice == "2":

            workflow = "Demand Forecasting and Inventory"

            print("\nROUTING TO FORECASTING AND INVENTORY AGENTS")

            product_id = input(
                "Product ID (example P001): "
            ).strip().upper()

            current_stock = int(
                input("Current stock quantity: ")
            )

            forecast_days = int(
                input("Forecast days (1-90): ")
            )

            lead_time_days = int(
                input("Supplier lead time in days: ")
            )

            safety_stock = int(
                input("Safety stock quantity: ")
            )

            inputs = {
                "product_id": product_id,
                "current_stock": current_stock,
                "forecast_days": forecast_days,
                "lead_time_days": lead_time_days,
                "safety_stock": safety_stock
            }

            if not 1 <= forecast_days <= 90:
                raise ValueError(
                    "Forecast days must be between 1 and 90."
                )

            result = run_marketmind_agents(
                product_id=product_id,
                current_stock=current_stock,
                forecast_days=forecast_days,
                lead_time_days=lead_time_days,
                safety_stock=safety_stock
            )

            print("\nFORECASTING WORKFLOW COMPLETED")

            print(result)

            inventory = result.get("inventory_analysis", {})
            inventory_status = inventory.get(
                "inventory_status", "Unknown"
            )

            review_required = inventory_status in [
                "Low", "Critical"
            ]

            warnings = [
                "Forecast uses synthetic demonstration data.",
                "Replenishment recommendation requires human approval."
            ]

            if review_required:

                record_exception(
                    workflow=workflow,
                    reason=(
                        "Inventory status is "
                        + inventory_status
                        + ". Replenishment requires human approval."
                    ),
                    details={
                        "product_id": product_id,
                        "inventory_analysis": inventory,
                        "business_decision": result.get(
                            "business_decision", {}
                        )
                    }
                )

            log_workflow(
                workflow=workflow,
                inputs=inputs,
                outputs=result,
                human_review_required=review_required,
                warnings=warnings
            )

        # -----------------------------------------
        # AGENT C: CUSTOMER SUPPORT
        # -----------------------------------------

        elif choice == "3":

            workflow = "Order Management and Customer Support"

            print("\nROUTING TO CUSTOMER SUPPORT AGENT")

            order_id = input(
                "Order ID (Enter to skip): "
            ).strip()

            question = input(
                "Customer question (Enter to skip): "
            ).strip()

            if not order_id and not question:
                raise ValueError(
                    "Enter an Order ID or customer question."
                )

            inputs = {
                "order_id": order_id,
                "customer_question": question
            }

            result = run_customer_support(
                order_id=order_id or None,
                question=question or None
            )

            print("\nCUSTOMER SUPPORT RESULTS")
            print("-" * 50)

            print("Order lookup:")
            print(result.get("order_lookup"))

            policy_support = result.get("policy_support")

            if policy_support:

                print("\nPolicy answer:")
                print(policy_support.get("answer"))

                print("\nPolicy sources:")

                for source in policy_support.get("sources", []):
                    print(source)

                print("\nWarnings:")

                for warning in policy_support.get("warnings", []):
                    print("-", warning)

            review_required = result.get(
                "human_review_required", False
            )

            warnings = (
                policy_support.get("warnings", [])
                if policy_support else []
            )

            if review_required:

                record_exception(
                    workflow=workflow,
                    reason=(
                        "Customer support response requires "
                        "human review due to policy exceptions."
                    ),
                    details={
                        "order_id": order_id,
                        "question": question,
                        "warnings": warnings
                    }
                )

            log_workflow(
                workflow=workflow,
                inputs=inputs,
                outputs=result,
                human_review_required=review_required,
                warnings=warnings
            )

            print("\nHuman review required:", review_required)

        else:

            print("\nInvalid choice. Select 1, 2 or 3.")
            return

    except (ValueError, FileNotFoundError) as error:

        print("\nWORKFLOW INPUT ERROR:", error)

        record_exception(
            workflow=workflow,
            reason=str(error),
            details=inputs
        )

    except Exception as error:

        print("\nWORKFLOW EXCEPTION:", error)
        print("This issue has been sent to the simulated review queue.")

        record_exception(
            workflow=workflow,
            reason=str(error),
            details=inputs
        )

    print("\n" + "=" * 60)
    print("COORDINATOR WORKFLOW FINISHED")
    print("=" * 60)


if __name__ == "__main__":
    run_coordinator()
