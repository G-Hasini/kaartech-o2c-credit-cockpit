# SAP O2C Credit Risk & Release Cockpit

## Business Scenario

In an Order-to-Cash (O2C) process, sales orders may be blocked when a customer's credit exposure, overdue receivables, payment behaviour, or order value indicates increased financial risk.

In a traditional process, credit teams may need to manually check multiple business indicators before deciding whether a sales order should be released, kept on hold, or sent for manual review.

This project proposes an SAP-style **O2C Credit Risk & Release Cockpit** that centralises credit information and provides explainable, risk-based decision support.

The application helps business users:

- Monitor sales orders
- Identify credit-blocked orders
- Prioritise high-risk orders
- Analyse customer credit exposure
- Monitor overdue receivables
- Evaluate payment behaviour
- Generate explainable risk recommendations
- Support credit-release decisions
- Demonstrate business edge cases
- Measure prototype business impact

---

# 1. Business Problem

The main business problem is:

> How can a business efficiently identify risky sales orders and make faster, more consistent credit-release decisions while maintaining human approval?

Important business factors include:

- Customer credit limit
- Current credit exposure
- Overdue receivables
- Average payment delay
- Previous late payments
- Sales order value
- Existing credit-block status

Without a centralised view, a credit manager may spend significant time reviewing these factors individually.

The proposed application combines these indicators into one business cockpit.

---

# 2. Proposed Solution

The solution is an interactive Streamlit application that represents an SAP-style O2C credit-management workflow.

The application provides:

1. Executive Dashboard
2. Credit Risk Queue
3. Order Review
4. AI Recommendation
5. Credit Decision
6. Business Impact
7. Edge Case Demonstration

The application follows a simplified O2C process:

```text
Sales Order
     ↓
Credit Check
     ↓
Credit Release
     ↓
Delivery
     ↓
Billing
     ↓
Payment