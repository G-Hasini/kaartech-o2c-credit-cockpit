import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="SAP O2C Credit Cockpit",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# SIMPLE CSS
# No HTML is used for the application content.
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

/* Main headings */
h1, h2, h3 {
    color: #102a43 !important;
}

/* Normal text */
p, label {
    color: #172b4d !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #ffffff;
}

/* Sidebar text */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #172b4d !important;
}

/* Buttons */
.stButton button {
    background-color: #1261a0;
    color: white !important;
    border-radius: 7px;
    border: none;
    font-weight: 600;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #d9e2ec;
    padding: 15px;
    border-radius: 10px;
}

/* Metric text */
[data-testid="stMetricLabel"] {
    color: #62758a !important;
}

[data-testid="stMetricValue"] {
    color: #102a43 !important;
}

/* Selectbox */
div[data-baseweb="select"] {
    background-color: white;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# DATA
# ============================================================

customers = pd.DataFrame({
    "Customer ID": [
        "CUST-1001",
        "CUST-1002",
        "CUST-1003",
        "CUST-1004",
        "CUST-1005",
        "CUST-1006",
        "CUST-1007",
        "CUST-1008",
        "CUST-1009",
        "CUST-1010"
    ],

    "Customer Name": [
        "ABC Manufacturing",
        "Global Auto Parts",
        "Prime Electronics",
        "Sunrise Retail",
        "Metro Engineering",
        "GreenTech Industries",
        "Nova Components",
        "Eastern Traders",
        "Future Machines",
        "Vertex Solutions"
    ],

    "Credit Limit": [
        1000000,
        1500000,
        800000,
        600000,
        1200000,
        900000,
        750000,
        500000,
        1100000,
        700000
    ],

    "Current Exposure": [
        850000,
        620000,
        720000,
        210000,
        980000,
        450000,
        680000,
        180000,
        950000,
        300000
    ],

    "Overdue Amount": [
        50000,
        0,
        145000,
        10000,
        180000,
        0,
        95000,
        0,
        220000,
        15000
    ],

    "Average Payment Delay": [
        28,
        8,
        42,
        12,
        51,
        6,
        36,
        9,
        58,
        15
    ],

    "Previous Late Payments": [
        4,
        1,
        7,
        2,
        9,
        0,
        5,
        1,
        11,
        2
    ]
})


orders = pd.DataFrame({
    "Order ID": [
        "SO-5001",
        "SO-5002",
        "SO-5003",
        "SO-5004",
        "SO-5005",
        "SO-5006",
        "SO-5007",
        "SO-5008",
        "SO-5009",
        "SO-5010",
        "SO-5011",
        "SO-5012"
    ],

    "Customer ID": [
        "CUST-1001",
        "CUST-1002",
        "CUST-1003",
        "CUST-1004",
        "CUST-1005",
        "CUST-1006",
        "CUST-1007",
        "CUST-1008",
        "CUST-1009",
        "CUST-1010",
        "CUST-1003",
        "CUST-1002"
    ],

    "Order Value": [
        320000,
        180000,
        275000,
        95000,
        410000,
        120000,
        250000,
        85000,
        450000,
        160000,
        210000,
        140000
    ],

    "Order Date": [
        "2026-08-10",
        "2026-08-11",
        "2026-08-08",
        "2026-08-12",
        "2026-08-07",
        "2026-08-13",
        "2026-08-09",
        "2026-08-14",
        "2026-08-06",
        "2026-08-12",
        "2026-08-13",
        "2026-08-14"
    ],

    "Credit Status": [
        "Blocked",
        "Blocked",
        "Blocked",
        "Released",
        "Blocked",
        "Released",
        "Blocked",
        "Released",
        "Blocked",
        "Released",
        "Blocked",
        "Released"
    ],

    "Delivery Status": [
        "Not Started",
        "Not Started",
        "Not Started",
        "Ready",
        "Not Started",
        "In Progress",
        "Not Started",
        "Completed",
        "Not Started",
        "Completed",
        "Not Started",
        "Completed"
    ],

    "Billing Status": [
        "Not Billed",
        "Not Billed",
        "Not Billed",
        "Not Billed",
        "Not Billed",
        "Not Billed",
        "Not Billed",
        "Billed",
        "Not Billed",
        "Billed",
        "Not Billed",
        "Billed"
    ]
})


# ============================================================
# RISK ENGINE
# ============================================================

def calculate_risk(row):

    score = 0
    reasons = []

    utilisation = (
        row["Current Exposure"] /
        row["Credit Limit"]
    ) * 100

    # Credit utilisation
    if utilisation >= 90:
        score += 30
        reasons.append("Credit utilisation is above 90%")

    elif utilisation >= 80:
        score += 25
        reasons.append("Credit utilisation is above 80%")

    elif utilisation >= 70:
        score += 15
        reasons.append("Credit utilisation is above 70%")

    # Overdue amount
    if row["Overdue Amount"] >= 200000:
        score += 25
        reasons.append("Very high overdue receivable")

    elif row["Overdue Amount"] >= 100000:
        score += 20
        reasons.append("High overdue receivable")

    elif row["Overdue Amount"] > 0:
        score += 10
        reasons.append("Customer has overdue receivables")

    # Payment delay
    if row["Average Payment Delay"] >= 50:
        score += 25
        reasons.append("Average payment delay exceeds 50 days")

    elif row["Average Payment Delay"] >= 30:
        score += 18
        reasons.append("Average payment delay exceeds 30 days")

    elif row["Average Payment Delay"] >= 20:
        score += 10
        reasons.append("Customer has moderate payment delays")

    # Order value
    if row["Order Value"] >= 400000:
        score += 15
        reasons.append("High-value sales order")

    elif row["Order Value"] >= 250000:
        score += 10
        reasons.append("Large sales order")

    # Previous late payments
    if row["Previous Late Payments"] >= 8:
        score += 15
        reasons.append("Frequent previous late payments")

    elif row["Previous Late Payments"] >= 4:
        score += 10
        reasons.append("Multiple previous late payments")

    elif row["Previous Late Payments"] >= 2:
        score += 5
        reasons.append("Previous late payment history")

    score = min(score, 100)

    if score >= 65:
        risk = "HIGH"
        recommendation = "KEEP ON HOLD"

    elif score >= 35:
        risk = "MEDIUM"
        recommendation = "MANUAL REVIEW"

    else:
        risk = "LOW"
        recommendation = "RECOMMEND RELEASE"

    return score, risk, reasons, recommendation


# ============================================================
# MASTER DATASET
# ============================================================

data = orders.merge(
    customers,
    on="Customer ID",
    how="left"
)

risk_results = data.apply(
    calculate_risk,
    axis=1
)

data["Risk Score"] = risk_results.apply(
    lambda x: x[0]
)

data["Risk"] = risk_results.apply(
    lambda x: x[1]
)

data["Risk Reasons"] = risk_results.apply(
    lambda x: x[2]
)

data["AI Recommendation"] = risk_results.apply(
    lambda x: x[3]
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def currency(value):

    if value >= 10000000:
        return f"₹{value / 10000000:.2f} Cr"

    elif value >= 100000:
        return f"₹{value / 100000:.2f} L"

    elif value >= 1000:
        return f"₹{value / 1000:.1f} K"

    return f"₹{value:,.0f}"


def show_process_flow(active):

    steps = [
        "Sales Order",
        "Credit Check",
        "Credit Release",
        "Delivery",
        "Billing",
        "Payment"
    ]

    cols = st.columns(len(steps))

    for i, step in enumerate(steps):

        with cols[i]:

            if step == active:

                st.info(
                    f"**{step}**"
                )

            else:

                st.write(
                    f"**{step}**"
                )

        if i < len(steps) - 1:
            pass


def page_header(title, subtitle):

    st.title(title)

    st.caption(subtitle)

    st.divider()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("SAP O2C")

    st.subheader("Credit Cockpit")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Select Module",
        [
            "🏠 Executive Dashboard",
            "📋 Credit Risk Queue",
            "🔎 Order Review",
            "🤖 AI Recommendation",
            "✅ Credit Decision",
            "📊 Business Impact",
            "🧪 Edge Case Demo"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### O2C Process")

    st.write("① Sales Order")
    st.write("↓")
    st.write("② Credit Check")
    st.write("↓")
    st.write("③ Credit Release")
    st.write("↓")
    st.write("④ Delivery")
    st.write("↓")
    st.write("⑤ Billing")
    st.write("↓")
    st.write("⑥ Payment")

    st.divider()

    st.info(
        "AI provides decision support. "
        "Final approval remains with the authorised business user."
    )


# ============================================================
# EXECUTIVE DASHBOARD
# ============================================================

if page == "🏠 Executive Dashboard":

    page_header(
        "🏠 Executive Dashboard",
        "Centralised monitoring of credit-blocked sales orders and customer credit risk."
    )

    st.subheader("Order-to-Cash Workflow")

    show_process_flow("Credit Check")

    st.divider()

    total_orders = len(data)

    blocked = data[
        data["Credit Status"] == "Blocked"
    ]

    blocked_count = len(blocked)

    high_risk_count = len(
        data[data["Risk"] == "HIGH"]
    )

    exposure = customers[
        "Current Exposure"
    ].sum()

    overdue = customers[
        "Overdue Amount"
    ].sum()

    # KPI ROW
    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.metric(
            "Sales Orders",
            total_orders
        )

    with c2:
        st.metric(
            "Credit Blocked",
            blocked_count
        )

    with c3:
        st.metric(
            "High Risk",
            high_risk_count
        )

    with c4:
        st.metric(
            "Credit Exposure",
            currency(exposure)
        )

    with c5:
        st.metric(
            "Overdue AR",
            currency(overdue)
        )

    st.divider()

    # PRIORITY QUEUE
    col1, col2 = st.columns([1.5, 1])

    with col1:

        st.subheader("🚨 Priority Credit Queue")

        priority = blocked.sort_values(
            ["Risk Score", "Order Value"],
            ascending=[False, False]
        ).head(5)

        display = priority[
            [
                "Order ID",
                "Customer Name",
                "Order Value",
                "Risk Score",
                "Risk",
                "AI Recommendation"
            ]
        ].copy()

        display["Order Value"] = display[
            "Order Value"
        ].apply(currency)

        st.dataframe(
            display,
            use_container_width=True,
            hide_index=True,
            height=250
        )

        st.info(
            "Orders are prioritised by risk score and order value."
        )

    with col2:

        st.subheader("📊 Risk Distribution")

        risk_df = data[
            "Risk"
        ].value_counts().reset_index()

        risk_df.columns = [
            "Risk",
            "Orders"
        ]

        fig = px.pie(
            risk_df,
            names="Risk",
            values="Orders",
            hole=0.55
        )

        fig.update_layout(
            margin=dict(
                l=10,
                r=10,
                t=10,
                b=10
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # CHARTS
    col1, col2 = st.columns([1.5, 1])

    with col1:

        st.subheader(
            "📈 Credit Exposure by Customer"
        )

        exposure_df = customers[
            [
                "Customer Name",
                "Current Exposure"
            ]
        ].sort_values(
            "Current Exposure",
            ascending=False
        )

        fig2 = px.bar(
            exposure_df,
            x="Customer Name",
            y="Current Exposure",
            labels={
                "Current Exposure": "Exposure (₹)"
            }
        )

        fig2.update_layout(
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    with col2:

        st.subheader(
            "💰 Overdue Receivables"
        )

        overdue_df = customers[
            customers["Overdue Amount"] > 0
        ][
            [
                "Customer Name",
                "Overdue Amount"
            ]
        ].sort_values(
            "Overdue Amount"
        )

        fig3 = px.bar(
            overdue_df,
            x="Overdue Amount",
            y="Customer Name",
            orientation="h",
            labels={
                "Overdue Amount": "Overdue (₹)"
            }
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    st.divider()

    st.success(
        "Dashboard successfully consolidates O2C credit-risk information into a single business view."
    )


# ============================================================
# CREDIT RISK QUEUE
# ============================================================

elif page == "📋 Credit Risk Queue":

    page_header(
        "📋 Credit Risk Queue",
        "Prioritised worklist for credit-blocked sales orders."
    )

    show_process_flow("Credit Check")

    st.divider()

    blocked = data[
        data["Credit Status"] == "Blocked"
    ].copy()

    col1, col2, col3 = st.columns(3)

    with col1:

        risks = st.multiselect(
            "Risk Level",
            ["HIGH", "MEDIUM", "LOW"],
            default=["HIGH", "MEDIUM", "LOW"]
        )

    with col2:

        customer_filter = st.multiselect(
            "Customer",
            sorted(
                blocked["Customer Name"].unique()
            )
        )

    with col3:

        minimum_order = st.number_input(
            "Minimum Order Value",
            min_value=0,
            value=0,
            step=50000
        )

    filtered = blocked[
        blocked["Risk"].isin(risks)
    ]

    if customer_filter:

        filtered = filtered[
            filtered["Customer Name"].isin(
                customer_filter
            )
        ]

    filtered = filtered[
        filtered["Order Value"] >= minimum_order
    ]

    filtered = filtered.sort_values(
        ["Risk Score", "Order Value"],
        ascending=[False, False]
    )

    st.subheader(
        f"Priority Queue — {len(filtered)} Orders"
    )

    queue = filtered[
        [
            "Order ID",
            "Customer Name",
            "Order Value",
            "Current Exposure",
            "Overdue Amount",
            "Risk Score",
            "Risk",
            "AI Recommendation"
        ]
    ].copy()

    queue["Order Value"] = queue[
        "Order Value"
    ].apply(currency)

    queue["Current Exposure"] = queue[
        "Current Exposure"
    ].apply(currency)

    queue["Overdue Amount"] = queue[
        "Overdue Amount"
    ].apply(currency)

    st.dataframe(
        queue,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Business purpose: allow credit teams to focus on the highest-risk blocked orders first."
    )


# ============================================================
# ORDER REVIEW
# ============================================================

elif page == "🔎 Order Review":

    page_header(
        "🔎 Order Review",
        "Detailed sales-order and customer credit assessment."
    )

    blocked = data[
        data["Credit Status"] == "Blocked"
    ]

    selected_order = st.selectbox(
        "Select Sales Order",
        blocked["Order ID"].tolist()
    )

    selected = data[
        data["Order ID"] == selected_order
    ].iloc[0]

    customer = customers[
        customers["Customer ID"] ==
        selected["Customer ID"]
    ].iloc[0]

    show_process_flow("Credit Check")

    st.divider()

    # SALES ORDER
    col1, col2, col3 = st.columns(3)

    with col1:

        st.subheader("📦 Sales Order")

        st.write(
            f"**Order ID:** {selected['Order ID']}"
        )

        st.write(
            f"**Order Date:** {selected['Order Date']}"
        )

        st.write(
            f"**Order Value:** {currency(selected['Order Value'])}"
        )

        st.write(
            f"**Credit Status:** {selected['Credit Status']}"
        )

        st.write(
            f"**Delivery:** {selected['Delivery Status']}"
        )

        st.write(
            f"**Billing:** {selected['Billing Status']}"
        )

    with col2:

        st.subheader("👤 Customer")

        utilisation = (
            customer["Current Exposure"] /
            customer["Credit Limit"]
        ) * 100

        st.write(
            f"**Customer:** {customer['Customer Name']}"
        )

        st.write(
            f"**Customer ID:** {customer['Customer ID']}"
        )

        st.write(
            f"**Credit Limit:** {currency(customer['Credit Limit'])}"
        )

        st.write(
            f"**Current Exposure:** {currency(customer['Current Exposure'])}"
        )

        st.write(
            f"**Credit Utilisation:** {utilisation:.1f}%"
        )

    with col3:

        st.subheader("💰 Payment Behaviour")

        st.write(
            f"**Overdue Amount:** {currency(customer['Overdue Amount'])}"
        )

        st.write(
            f"**Average Payment Delay:** {customer['Average Payment Delay']} days"
        )

        st.write(
            f"**Previous Late Payments:** {customer['Previous Late Payments']}"
        )

        st.write(
            f"**Risk Score:** {selected['Risk Score']}/100"
        )

        st.write(
            f"**Risk:** {selected['Risk']}"
        )

    st.divider()

    st.subheader("⚠ Risk Drivers")

    for reason in selected["Risk Reasons"]:

        st.warning(reason)


# ============================================================
# AI RECOMMENDATION
# ============================================================

elif page == "🤖 AI Recommendation":

    page_header(
        "🤖 AI Recommendation",
        "Explainable AI-assisted decision support for credit release."
    )

    blocked = data[
        data["Credit Status"] == "Blocked"
    ]

    selected_order = st.selectbox(
        "Select Sales Order",
        blocked["Order ID"].tolist()
    )

    selected = data[
        data["Order ID"] == selected_order
    ].iloc[0]

    show_process_flow("Credit Check")

    st.divider()

    # RISK ASSESSMENT
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Risk Assessment")

        st.metric(
            "Risk Score",
            f"{selected['Risk Score']}/100"
        )

        if selected["Risk"] == "HIGH":

            st.error("🔴 HIGH RISK")

        elif selected["Risk"] == "MEDIUM":

            st.warning("🟠 MEDIUM RISK")

        else:

            st.success("🟢 LOW RISK")

    # AI RECOMMENDATION
    with col2:

        st.subheader("AI Recommendation")

        if selected["Risk"] == "HIGH":

            st.error(
                "🔴 KEEP ON HOLD"
            )

            st.write(
                "High credit risk detected. "
                "Authorised credit review is required."
            )

        elif selected["Risk"] == "MEDIUM":

            st.warning(
                "🟠 MANUAL REVIEW"
            )

            st.write(
                "Moderate risk detected. "
                "Credit manager review is recommended."
            )

        else:

            st.success(
                "🟢 RECOMMEND RELEASE"
            )

            st.write(
                "Lower risk detected. "
                "Release can be considered after validation."
            )

    st.divider()

    st.subheader(
        "Why was this recommendation generated?"
    )

    for i, reason in enumerate(
        selected["Risk Reasons"],
        start=1
    ):

        st.write(
            f"{i}. {reason}"
        )

    st.divider()

    st.info(
        "Important: The recommendation is decision support. "
        "The final business decision remains with the authorised user."
    )


# ============================================================
# CREDIT DECISION
# ============================================================

elif page == "✅ Credit Decision":

    page_header(
        "✅ Credit Decision",
        "Business validation and authorised credit-manager decision."
    )

    blocked = data[
        data["Credit Status"] == "Blocked"
    ]

    selected_order = st.selectbox(
        "Select Sales Order",
        blocked["Order ID"].tolist()
    )

    selected = data[
        data["Order ID"] == selected_order
    ].iloc[0]

    show_process_flow("Credit Release")

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Order Value",
            currency(selected["Order Value"])
        )

    with c2:
        st.metric(
            "Risk Score",
            selected["Risk Score"]
        )

    with c3:
        st.metric(
            "Risk",
            selected["Risk"]
        )

    with c4:
        st.metric(
            "Current Status",
            "BLOCKED"
        )

    st.divider()

    st.subheader(
        "🛡 Business Validation"
    )

    customer = customers[
        customers["Customer ID"] ==
        selected["Customer ID"]
    ].iloc[0]

    utilisation = (
        customer["Current Exposure"] /
        customer["Credit Limit"]
    ) * 100

    if utilisation >= 90:

        st.error(
            f"❌ Credit utilisation is {utilisation:.1f}% — above the critical threshold."
        )

    else:

        st.success(
            f"✅ Credit utilisation is {utilisation:.1f}%."
        )

    if customer["Overdue Amount"] > 0:

        st.warning(
            f"⚠ Customer has overdue receivables of "
            f"{currency(customer['Overdue Amount'])}."
        )

    else:

        st.success(
            "✅ No overdue receivables."
        )

    if customer["Average Payment Delay"] >= 50:

        st.error(
            "❌ Average payment delay exceeds 50 days."
        )

    else:

        st.success(
            "✅ Payment delay is below the critical threshold."
        )

    st.divider()

    st.subheader(
        "Credit Manager Decision"
    )

    decision = st.radio(
        "Select Decision",
        [
            "Release Order",
            "Keep on Hold"
        ]
    )

    if decision == "Release Order":

        if selected["Risk"] == "HIGH":

            st.error(
                "⚠ High-risk order requires authorised override."
            )

            override = st.checkbox(
                "I am an authorised credit manager and approve the override."
            )

            if override:

                if st.button(
                    "🔓 Confirm Authorised Release"
                ):

                    st.success(
                        f"{selected_order} released after authorised override."
                    )

                    st.info(
                        "Next O2C step: Delivery"
                    )

        else:

            if st.button(
                "🔓 Confirm Release"
            ):

                st.success(
                    f"{selected_order} released successfully."
                )

                st.info(
                    "Next O2C step: Delivery"
                )

    else:

        if st.button(
            "🔒 Confirm Hold"
        ):

            st.warning(
                f"{selected_order} remains on credit hold."
            )


# ============================================================
# BUSINESS IMPACT
# ============================================================

elif page == "📊 Business Impact":

    page_header(
        "📊 Business Impact",
        "Before-and-after view of the proposed O2C credit decision process."
    )

    show_process_flow("Credit Release")

    st.divider()

    st.subheader("Before vs After")

    col1, col2 = st.columns(2)

    with col1:

        st.error("❌ BEFORE")

        st.write(
            "• Manual order prioritisation"
        )

        st.write(
            "• Fragmented risk visibility"
        )

        st.write(
            "• Time-consuming credit review"
        )

        st.write(
            "• Limited decision support"
        )

        st.write(
            "• Inconsistent validation"
        )

        st.write(
            "• Separate approval process"
        )

    with col2:

        st.success("✅ AFTER")

        st.write(
            "• Risk-prioritised queue"
        )

        st.write(
            "• Centralised O2C cockpit"
        )

        st.write(
            "• Explainable risk recommendation"
        )

        st.write(
            "• Customer exposure visibility"
        )

        st.write(
            "• Business-rule validation"
        )

        st.write(
            "• Human-in-the-loop approval"
        )

    st.divider()

    st.subheader(
        "📊 Quantified Prototype Impact"
    )

    total_exposure = customers[
        "Current Exposure"
    ].sum()

    total_overdue = customers[
        "Overdue Amount"
    ].sum()

    high = len(
        data[data["Risk"] == "HIGH"]
    )

    blocked_count = len(
        data[data["Credit Status"] == "Blocked"]
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Orders Prioritised",
            blocked_count
        )

    with c2:

        st.metric(
            "High Risk Orders",
            high
        )

    with c3:

        st.metric(
            "Credit Exposure",
            currency(total_exposure)
        )

    with c4:

        st.metric(
            "Overdue AR",
            currency(total_overdue)
        )

    st.divider()

    st.info(
        "These are prototype/sample-data metrics and are not claimed production savings."
    )


# ============================================================
# EDGE CASE DEMO
# ============================================================

elif page == "🧪 Edge Case Demo":

    page_header(
        "🧪 Edge Case Demonstration",
        "Demonstrate how the cockpit handles important business exceptions."
    )

    scenario = st.selectbox(
        "Select Scenario",
        [
            "🔴 High Risk — Release Attempt",
            "🟠 Medium Risk — Manual Review",
            "🟢 Low Risk — Release Recommendation",
            "⚠ Overdue Receivable — Credit Concern"
        ]
    )

    st.divider()

    # HIGH RISK
    if scenario == "🔴 High Risk — Release Attempt":

        selected = data[
            data["Risk"] == "HIGH"
        ].sort_values(
            "Risk Score",
            ascending=False
        ).iloc[0]

        st.subheader(
            selected["Order ID"]
        )

        st.write(
            f"**Customer:** {selected['Customer Name']}"
        )

        st.write(
            f"**Order Value:** {currency(selected['Order Value'])}"
        )

        st.write(
            f"**Risk Score:** {selected['Risk Score']}/100"
        )

        st.error(
            "🔴 HIGH RISK"
        )

        st.warning(
            "Normal release should be blocked."
        )

        st.info(
            "An authorised credit-manager override is required."
        )

        st.write(
            "Expected workflow:"
        )

        st.write(
            "HIGH RISK → Release Attempt → "
            "Release Blocked → Authorised Override"
        )

    # MEDIUM RISK
    elif scenario == "🟠 Medium Risk — Manual Review":

        medium = data[
            data["Risk"] == "MEDIUM"
        ]

        if len(medium) > 0:

            selected = medium.iloc[0]

            st.subheader(
                selected["Order ID"]
            )

            st.write(
                f"**Customer:** {selected['Customer Name']}"
            )

            st.write(
                f"**Risk Score:** {selected['Risk Score']}/100"
            )

            st.warning(
                "🟠 MEDIUM RISK"
            )

            st.info(
                "Manual credit review is required before release."
            )

        else:

            st.info(
                "No medium-risk order is currently available."
            )

    # LOW RISK
    elif scenario == "🟢 Low Risk — Release Recommendation":

        low = data[
            data["Risk"] == "LOW"
        ]

        if len(low) > 0:

            selected = low.iloc[0]

            st.subheader(
                selected["Order ID"]
            )

            st.write(
                f"**Customer:** {selected['Customer Name']}"
            )

            st.write(
                f"**Risk Score:** {selected['Risk Score']}/100"
            )

            st.success(
                "🟢 LOW RISK"
            )

            st.info(
                "Release can be considered after business validation."
            )

        else:

            st.info(
                "No low-risk order is currently available."
            )

    # OVERDUE
    else:

        selected = customers.sort_values(
            "Overdue Amount",
            ascending=False
        ).iloc[0]

        st.subheader(
            selected["Customer Name"]
        )

        st.write(
            f"**Overdue Amount:** {currency(selected['Overdue Amount'])}"
        )

        st.write(
            f"**Average Payment Delay:** "
            f"{selected['Average Payment Delay']} days"
        )

        st.error(
            "Significant overdue receivables increase credit risk."
        )

        st.warning(
            "Credit review should be performed before releasing additional exposure."
        )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "SAP O2C Credit Risk & Release Cockpit | "
    "Assessment Prototype | "
    "AI-Assisted Decision Support | "
    "Human-in-the-Loop Validation"
)