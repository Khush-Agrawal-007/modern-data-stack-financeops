# Dashboard Guide

## Vyapar360 FinanceOps Analytics Dashboard

**Target Audience:** SME Business Owners, CFOs, and Operations Managers.
**Objective:** Provide a holistic, trustworthy, and actionable view of the business's financial health, customer engagement, product inventory, and operational pipeline.

---

## Page-by-Page Interpretation

### 1. Executive Overview
This page is the starting point for daily or weekly health checks. It provides the "Big Picture".
- **KPIs:** Watch the **Net Revenue** and **Estimated GST**. This answers "How much money did we actually make, and what do we owe the government?"
- **Cancellation Rate:** If this spikes above 2%, investigate the Product Performance page immediately.
- **Data Quality Alert:** Always check this first. If it says anything other than "0 High Severity Issues", the numbers on the dashboard might be temporarily unreliable.

### 2. Finance Performance
Designed for the CFO to review monthly ledger closeouts.
- **Valid vs Net Area Chart:** The gap between these two lines represents lost revenue due to cancellations.
- **Matrix:** Use this for hard numbers required for monthly P&L statements.

### 3. Customer Intelligence
Designed for the Marketing and Sales teams.
- **RFM Segments:** "Champions" are your best customers—consider sending them loyalty rewards. "At Risk" customers used to buy often but haven't recently—they need a win-back email campaign.
- **Frequency vs Monetary Scatter:** Look for outliers in the top right. These are high-volume, high-value whales.

### 4. Product Performance
Designed for Inventory and Supply Chain managers.
- **High Cancellation Items:** Stop sourcing or investigate the quality of these items immediately, as they cost money to ship and process refunds for.
- **Slow Moving Inventory:** These items are taking up warehouse space. Consider a discount sale to liquidate them.

### 5. Daily Sales Trend
Designed for the Operations Manager to monitor daily heartbeat.
- **Rolling Averages:** E-commerce sales drop on weekends. The 7-day and 30-day rolling averages smooth out these weekend dips so you can see if the overall trend is actually going up or down.

### 6. Data Quality Monitor
Designed for the Data Engineering team.
- **Missing Customers:** Indicates a bug in the source Excel file tracking.
- **Severity Levels:** A "High" severity means a KPI is fundamentally wrong (like negative revenue). A "Low" severity might just mean a missing product description.
