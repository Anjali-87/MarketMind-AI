# ShopWise-AI
### AI-Powered E-Commerce Marketplace Operations Assistant

ShopWise-AI is an intelligent e-commerce marketplace operations assistant designed to improve product discovery, demand forecasting, inventory management, and customer support using machine learning, multi-agent workflows, and Retrieval-Augmented Generation (RAG).

## Key Features

### 1. Product Discovery and Comparison
- Search products using keywords.
- Filter products by price and customer rating.
- Compare product specifications, sellers, delivery estimates, and warranty details.
- Generate product recommendations.

### 2. Demand Forecasting and Inventory Management
- Analyze historical product sales data.
- Forecast future demand for individual products.
- Identify sales trends.
- Calculate lead-time demand and reorder points.
- Detect low-stock situations.
- Suggest inventory reorder quantities.

### 3. Order Management and Customer Support
- Look up customer orders.
- Retrieve relevant delivery and support policies.
- Answer customer questions using the knowledge base.
- Identify missing policy information.
- Flag cases requiring human review.

### 4. Retrieval-Augmented Generation (RAG)
- Load TXT and PDF knowledge-base documents.
- Extract document name, version, effective date, and status.
- Split documents into searchable chunks.
- Store and retrieve information using ChromaDB.
- Generate answers using retrieved document content.
- Provide source-document information.
- Flag sample policies and missing information.

### 5. Audit and Human Review
- Maintain workflow audit logs.
- Record warnings and exceptions.
- Add cases requiring review to a human-review queue.
- Preserve workflow inputs and outputs for traceability.

## System Architecture

```text
                    USER
                      |
                      v
             WORKFLOW COORDINATOR
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       PRODUCT    FORECASTING   CUSTOMER
      DISCOVERY   & INVENTORY   SUPPORT
          |           |           |
          v           v           v
       Product      Demand       Order
       Agent        Agent        Lookup
                       |
                  Sales Agent
                       |
                Inventory Agent
                       |
                 Decision Agent
                       |
          +------------+------------+
          |                         |
          v                         v
      AUDIT LOGGER            HUMAN REVIEW
                                  QUEUE

              CUSTOMER SUPPORT
                      |
                      v
                 RAG PIPELINE
                      |
          +-----------+-----------+
          |           |           |
        Loader     Splitter    Retriever
                                  |
                               ChromaDB
                                  |
                          Policy Validation
                                  |
                          Source Information
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Vector Database | ChromaDB |
| PDF Processing | pypdf |
| Data Storage | CSV, JSONL, TXT |
| Version Control | Git and GitHub |

## Project Structure

```text
ShopWise-AI/
│
├── data/
│   ├── datasets/
│   │   ├── product_catalog.csv
│   │   ├── product_daily_sales.csv
│   │   └── sample_orders.csv
│   │
│   └── knowledge_base/
│       ├── delivery_policy.txt
│       ├── inventory_policy.txt
│       ├── refund_policy.txt
│       ├── support_procedures.txt
│       └── warranty_policy.txt
│
├── models/
│   └── demand_forecasting_model.pkl
│
├── modules/
│   ├── agents/
│   │   ├── agent_orchestrator.py
│   │   ├── customer_support_agent.py
│   │   ├── decision_agent.py
│   │   ├── demand_agent.py
│   │   ├── inventory_agent.py
│   │   ├── product_agent.py
│   │   └── sales_agent.py
│   │
│   ├── audit/
│   │   ├── audit_logger.py
│   │   └── review_queue.py
│   │
│   ├── forecasting/
│   │   ├── data_preprocessing.py
│   │   ├── evaluate.py
│   │   ├── predict.py
│   │   └── train.py
│   │
│   ├── rag/
│   │   ├── answer_generator.py
│   │   ├── document_loader.py
│   │   ├── policy_validator.py
│   │   ├── rag_pipeline.py
│   │   ├── retriever.py
│   │   ├── text_splitter.py
│   │   └── vector_store.py
│   │
│   └── workflows/
│       └── workflow_coordinator.py
│
├── reports/
│   ├── forecast_evaluation.csv
│   ├── future_demand_forecast.csv
│   └── product_performance.csv
│
├── src/
├── backend/
├── frontend/
├── database/
├── notebooks/
├── tests/
│
├── requirements.txt
├── README.md
└── LICENSE
```

## Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/Anjali-87/MarketMind-AI.git
cd MarketMind-AI
```

*The URL above is your previously shared repository URL. Update it if you have renamed the GitHub repository.*

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Project

Run all commands from the project root directory.

### Workflow Coordinator

```bash
python -m modules.workflows.workflow_coordinator
```

Select one of the following workflows:

1. Product Discovery and Comparison
2. Demand Forecasting and Inventory
3. Order Management and Customer Support

### Demand Forecasting

Train the model:

```bash
python -m modules.forecasting.train
```

Evaluate the model:

```bash
python -m modules.forecasting.evaluate
```

Generate a demand forecast:

```bash
python -m modules.forecasting.predict
```

### RAG Pipeline

```bash
python -m modules.rag.rag_pipeline
```

Enter a question about refunds, delivery, warranty, inventory, or customer support.

## Demand Forecasting Dataset

The forecasting dataset contains:
- 14,600 records.
- 40 unique product IDs.
- 365 daily records per product.
- Daily units sold.
- Promotion indicators.
- Seasonal-event information.

The forecasting module uses historical sales features and machine-learning techniques to estimate future product demand.

The evaluation module compares:
- Random Forest
- Previous-day baseline
- Previous-week baseline
- Seven-day average
- Hybrid forecasting approach

Evaluation results are stored in:

`reports/forecast_evaluation.csv`

## Knowledge Base and Policy Validation

The knowledge base contains documents covering:
- Refund and return policies.
- Delivery policies.
- Warranty information.
- Inventory rules.
- Customer support procedures.

Retrieved answers include source-document metadata such as document name, version, effective date, and status.

**Note:** The included policy documents are sample documents, not official business policies. The system identifies sample policies and flags cases requiring further review.

## Audit and Human Review

ShopWise-AI maintains:

- `reports/audit_log.jsonl`
- `reports/human_review_queue.jsonl`

These files record workflow activity, warnings, and exceptions requiring human attention.

The human-review queue is a simulated review mechanism and does not send real-time notifications.

## Current Limitations

ShopWise-AI is currently an MVP/prototype.

- Product, order, policy, and sales datasets are sample or synthetic data.
- RAG uses document retrieval and deterministic extractive answer generation.
- Policy validation uses rule-based checks.
- Human review is simulated through a local queue.
- Live retailer, payment, and order-management integrations are not implemented.
- The system does not automatically execute purchases, refunds, or stock updates.

## Future Enhancements

- Integrate live e-commerce APIs.
- Develop a production-ready user interface.
- Introduce LLM-based response generation with grounded citations.
- Improve semantic policy-conflict detection.
- Connect human-review workflows to real notifications.
- Implement authentication and role-based access control.
- Expand automated testing and deployment.

## License

See the [LICENSE](LICENSE) file for licensing information.