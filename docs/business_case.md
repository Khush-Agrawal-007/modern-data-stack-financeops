# Business Case: Vyapar360 FinanceOps Analytics

## 1. Business Context
Vyapar360 represents an Indian Small/Medium Enterprise (SME) dealing with retail and wholesale distribution. The business moves significant volume (over 500,000 transaction lines) but lacks a centralized data strategy. 
Currently, the business relies on manually exported Excel spreadsheets. This manual process causes severe reporting delays, miscalculations in revenue due to obscured cancellation records, and zero visibility into customer retention metrics.

## 2. Stakeholder Pain Points
- **The CFO:** "I spend three days at the end of every month manually filtering out cancelled orders in Excel just to figure out our true Net Revenue and what we owe in estimated GST."
- **The Operations Manager:** "We have a warehouse full of products, but I don't know which ones are moving slowly and which ones are being returned by customers constantly. We are losing money on logistics for bad products."
- **The Marketing Lead:** "We treat every customer the same. I want to know who our VIPs are so we can reward them, and who is at risk of leaving so we can send them a discount code."

## 3. Expected Decisions Enabled
By moving from manual Excel to an automated pipeline and Power BI dashboard, the business can now:
1. **Financial Precision:** Instantly close the monthly books with pre-calculated, verified Net Revenue and a flat 18% estimated GST calculation.
2. **Inventory Optimization:** Immediately halt the procurement of products flagged with a "High Cancellation" rate (>20%), saving operational costs.
3. **Targeted Marketing:** Utilize the RFM (Recency, Frequency, Monetary) segmentation to launch targeted email campaigns to the "Champions" and "Potential Loyalists" segments.
4. **Data Trust:** Rely on the `mart_data_quality` view to know immediately if the source data contains critical errors (like negative prices) before presenting numbers to the board.

## 4. Project Boundaries
This project establishes the foundation (Data Engineering, Pipeline Orchestration, and Business Intelligence). 
It deliberately avoids overly complex cloud architectures (AWS/Databricks) to match the realistic budget constraints of an SME, utilizing open-source tools (PostgreSQL, Airflow, dbt) to achieve enterprise-grade reliability at zero software cost.

## 5. Ethical Dataset Note
*The dataset used for this project is a public retail transaction dataset. It has been adapted and cleansed to serve as a proxy for an Indian SME finance operations scenario. No proprietary, sensitive, or real client data is contained within this repository.*
