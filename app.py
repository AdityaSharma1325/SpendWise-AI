import streamlit as st
import pandas as pd
import plotly.express as px
from categorizer import categorize
from insights import get_insights
from score import calculate_financial_score
from report import generate_pdf

st.set_page_config(
    page_title="SpendWise AI",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    #MainMenu, header, footer { visibility: hidden; }
    .main > div { padding: 0 3rem; }
    .app-header {
        text-align: center;
        padding: 2rem 0 0.5rem 0;
    }
    .app-header h1 {
        font-size: 3rem;
        font-weight: 700;
        color: #0d7c3f;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .app-header p {
        font-size: 1.1rem;
        color: #5f6b7a;
        margin: 0.3rem 0 0 0;
    }
    .st-emotion-cache-1v0mbdj {
        border: none !important;
    }
    .highlight-card {
        background: #f0fdf4;
        border: 1px solid #bbf7d0;
        border-radius: 12px;
        padding: 1rem 1.25rem;
        margin: 0.5rem 0;
        color: #166534;
        font-size: 0.95rem;
    }
    .recommendation-card {
        background: #f8fafc;
        border-left: 4px solid #0d9488;
        border-radius: 10px;
        padding: 1rem 1.25rem;
        margin: 0.6rem 0;
        color: #1e293b;
        font-size: 0.95rem;
    }
    .section-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: #0f172a;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e2e8f0;
    }
    .health-score-box {
        background: #f0fdf4;
        border: 1px solid #bbf7d0;
        border-radius: 16px;
        padding: 1.5rem 2rem;
        text-align: center;
        margin: 1rem 0;
    }
    .health-score-number {
        font-size: 3rem;
        font-weight: 800;
        line-height: 1;
    }
    .health-score-status {
        font-size: 1.25rem;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    .stProgress > div > div > div > div {
        background: #0d9488;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="app-header">
    <h1>💰 SpendWise AI</h1>
    <p>Upload your bank statement and get instant spending insights powered by AI</p>
</div>
""", unsafe_allow_html=True)

session_defaults = {
    "transactions": None,
    "categorized_data": None,
    "total_income": 0,
    "total_expenses": 0,
    "net_savings": 0,
    "top_category": "N/A",
    "insights": [],
    "pdf_report": None,
    "uploaded_file_name": None,
    "financial_health": None,
}
for key, value in session_defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

upload_col, reset_col = st.columns([5, 1])
with upload_col:
    uploaded_file = st.file_uploader(
        "📂 Upload your transaction CSV",
        type=["csv"],
        help="File must contain Date, Description, and Amount columns.",
    )
with reset_col:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Reset Analysis", use_container_width=True):
        for key in session_defaults:
            st.session_state[key] = session_defaults[key]
        st.rerun()

if uploaded_file is None and st.session_state.categorized_data is None:
    st.info("👆 Start by uploading a CSV file to analyze your spending.")
    st.stop()

needs_reprocess = st.session_state.categorized_data is None
if uploaded_file is not None:
    needs_reprocess = (
        needs_reprocess
        or st.session_state.uploaded_file_name != uploaded_file.name
    )

if needs_reprocess:
    if uploaded_file is None:
        st.session_state.uploaded_file_name = None
        st.stop()
    st.session_state.uploaded_file_name = uploaded_file.name

    raw_data = pd.read_csv(uploaded_file)

    required_columns = {"Date", "Description", "Amount"}
    missing_columns = required_columns - set(raw_data.columns)
    if missing_columns:
        st.error(f"Missing required columns: {', '.join(sorted(missing_columns))}")
        st.stop()

    st.session_state.transactions = raw_data

    with st.spinner("🤖 Categorizing your transactions with AI..."):
        raw_data["Category"] = raw_data["Description"].apply(categorize)

    raw_data["Amount"] = pd.to_numeric(raw_data["Amount"], errors="coerce")
    raw_data = raw_data.dropna(subset=["Amount"])
    raw_data["Date"] = pd.to_datetime(raw_data["Date"], errors="coerce")

    st.session_state.categorized_data = raw_data.copy()

    income_records = raw_data[raw_data["Amount"] > 0]
    expense_records = raw_data[raw_data["Amount"] < 0].copy()
    expense_records["Amount"] = expense_records["Amount"].abs()

    st.session_state.total_income = income_records["Amount"].sum()
    st.session_state.total_expenses = expense_records["Amount"].sum()
    st.session_state.net_savings = st.session_state.total_income - st.session_state.total_expenses

    category_spending = (
        expense_records.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    st.session_state.top_category = (
        category_spending.iloc[0]["Category"] if not category_spending.empty else "N/A"
    )

    with st.spinner("🧠 Generating personalized financial insights..."):
        st.session_state.insights = get_insights(raw_data)

    st.session_state.financial_health = calculate_financial_score(raw_data)

    top_expenses = expense_records.nlargest(5, "Amount")
    top_expenses_pdf = []
    for _, row in top_expenses.iterrows():
        top_expenses_pdf.append(
            {
                "date_formatted": row["Date"].strftime("%d %b %Y") if pd.notna(row["Date"]) else "Unknown",
                "description": row["Description"],
                "category": row["Category"],
                "amount": row["Amount"],
            }
        )

    st.session_state.pdf_report = generate_pdf(
        total_income=st.session_state.total_income,
        total_expenses=st.session_state.total_expenses,
        net_savings=st.session_state.net_savings,
        top_category=st.session_state.top_category,
        top_expenses=top_expenses_pdf,
        recommendations=st.session_state.insights if st.session_state.insights else [],
    )

categorized_data = st.session_state.categorized_data
total_income = st.session_state.total_income
total_expenses = st.session_state.total_expenses
net_savings = st.session_state.net_savings
top_category = st.session_state.top_category

income_records = categorized_data[categorized_data["Amount"] > 0]
expense_records = categorized_data[categorized_data["Amount"] < 0].copy()
expense_records["Amount"] = expense_records["Amount"].abs()

category_spending = (
    expense_records.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

st.markdown('<div class="section-title">📊 Monthly Spending Dashboard</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("💰 Total Income", f"₹{total_income:,.0f}")
with col2:
    st.metric("💸 Total Expenses", f"₹{total_expenses:,.0f}")
with col3:
    delta_color = "normal" if net_savings >= 0 else "inverse"
    st.metric("🏦 Net Savings", f"₹{net_savings:,.0f}", delta_color=delta_color)
with col4:
    st.metric("🏷️ Top Spending Category", top_category)

financial_health = st.session_state.financial_health
health_score = financial_health["score"]
health_status = financial_health["status"]

status_colors = {
    "Excellent": "#0d7c3f",
    "Good": "#0d9488",
    "Needs Improvement": "#d97706",
    "Poor": "#dc2626",
}
status_color = status_colors.get(health_status, "#334155")

st.markdown('<div class="section-title">🏥 Financial Health Score</div>', unsafe_allow_html=True)

health_col1, health_col2 = st.columns([2, 1])

with health_col1:
    st.progress(health_score / 100)
    st.markdown(
        f'<div class="health-score-box">'
        f'<div class="health-score-number" style="color: {status_color};">{health_score}/100</div>'
        f'<div class="health-score-status" style="color: {status_color};">{health_status}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

with health_col2:
    deductions = []
    if total_income > 0 and net_savings < 0.2 * total_income:
        deductions.append("⚠️ Savings below 20% of income")
    if total_expenses > 0:
        cats = expense_records.groupby("Category")["Amount"].sum()
        food_pct = cats.get("Food", 0) / total_expenses if "Food" in cats else 0
        if food_pct > 0.30:
            deductions.append("🍕 Food spending over 30%")
        ent_pct = cats.get("Entertainment", 0) / total_expenses if "Entertainment" in cats else 0
        if ent_pct > 0.20:
            deductions.append("🎬 Entertainment spending over 20%")
    if total_expenses > total_income:
        deductions.append("💥 Expenses exceed income")

    st.markdown("**Why this score?**")
    if deductions:
        for d in deductions:
            st.markdown(f'<div style="color: #64748b; font-size: 0.9rem; margin: 0.3rem 0;">{d}</div>', unsafe_allow_html=True)
    else:
        st.markdown("✅ No major deductions applied.")

st.markdown('<div class="section-title">📈 Spending Trends</div>', unsafe_allow_html=True)

date_filtered = expense_records.dropna(subset=["Date"])
daily_spending = date_filtered.groupby(date_filtered["Date"].dt.date)["Amount"].sum().reset_index()
daily_spending.columns = ["Date", "Amount"]
daily_spending = daily_spending.sort_values("Date")

line_chart = px.line(
    daily_spending,
    x="Date",
    y="Amount",
    markers=True,
    line_shape="spline",
    color_discrete_sequence=["#0d9488"],
)
line_chart.update_layout(
    margin=dict(t=10, b=10, l=10, r=10),
    xaxis=dict(title=None, tickformat="%d %b"),
    yaxis=dict(title="Daily Expenses (₹)"),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#334155"),
    hovermode="x unified",
)
line_chart.update_traces(
    hovertemplate="%{x|%d %b %Y}<br>₹%{y:,.0f}<extra></extra>"
)
st.plotly_chart(line_chart, use_container_width=True)

st.markdown('<div class="section-title">📈 Spending Breakdown</div>', unsafe_allow_html=True)

chart_left, chart_right = st.columns(2)

with chart_left:
    st.markdown("**Category Distribution**")
    pie = px.pie(
        category_spending,
        names="Category",
        values="Amount",
        hole=0.45,
        color_discrete_sequence=px.colors.sequential.Tealgrn,
    )
    pie.update_layout(
        margin=dict(t=0, b=0, l=0, r=0),
        showlegend=True,
        legend=dict(orientation="h", y=-0.2),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#334155"),
    )
    st.plotly_chart(pie, use_container_width=True)

with chart_right:
    st.markdown("**Top Spending Categories**")
    top_categories = category_spending.head(6)
    bar = px.bar(
        top_categories,
        x="Amount",
        y="Category",
        orientation="h",
        text=top_categories["Amount"].apply(lambda x: f"₹{x:,.0f}"),
        color="Amount",
        color_continuous_scale="Tealgrn",
    )
    bar.update_layout(
        margin=dict(t=0, b=0, l=0, r=0),
        xaxis=dict(visible=False),
        yaxis=dict(
            title=None,
            categoryorder="total ascending",
        ),
        coloraxis_showscale=False,
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#334155"),
    )
    bar.update_traces(textposition="outside")
    st.plotly_chart(bar, use_container_width=True)

st.markdown('<div class="section-title">⭐ Spending Highlights</div>', unsafe_allow_html=True)

top_expenses = expense_records.nlargest(5, "Amount")

highlights_col1, highlights_col2 = st.columns([2, 1])

with highlights_col1:
    st.markdown("**Top 5 Largest Expenses**")
    top_table = top_expenses[["Date", "Description", "Category", "Amount"]].copy()
    top_table["Date"] = top_table["Date"].apply(lambda x: x.strftime("%d %b %Y") if pd.notna(x) else "Unknown")
    top_table["Amount"] = top_table["Amount"].apply(lambda x: f"₹{x:,.0f}")
    top_table.columns = ["Date", "Description", "Category", "Amount"]
    st.dataframe(top_table, use_container_width=True, hide_index=True)

with highlights_col2:
    st.markdown("**Quick Stats**")
    avg_transaction = expense_records["Amount"].mean()
    highest_category = category_spending.iloc[0]["Category"] if not category_spending.empty else "N/A"
    highest_amount = category_spending.iloc[0]["Amount"] if not category_spending.empty else 0
    st.markdown(
        f"""
        <div class="highlight-card">
            📉 <strong>Avg expense:</strong> ₹{avg_transaction:,.0f}
        </div>
        <div class="highlight-card">
            🏷️ <strong>Top category:</strong> {highest_category}
        </div>
        <div class="highlight-card">
            💰 <strong>Highest category spend:</strong> ₹{highest_amount:,.0f}
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="section-title">💡 Smart Recommendations</div>', unsafe_allow_html=True)

ai_recommendations = st.session_state.insights

if ai_recommendations:
    for recommendation in ai_recommendations:
        st.markdown(
            f'<div class="recommendation-card">{recommendation}</div>',
            unsafe_allow_html=True,
        )

st.download_button(
    label="📄 Download Financial Report",
    data=st.session_state.pdf_report,
    file_name="SpendWise_AI_Report.pdf",
    mime="application/pdf",
)

with st.expander("📋 View All Categorized Transactions"):
    display_data = categorized_data[["Date", "Description", "Amount", "Category"]].copy()
    display_data["Date"] = display_data["Date"].apply(lambda x: x.strftime("%d %b %Y") if pd.notna(x) else "Unknown")
    display_data["Amount"] = display_data["Amount"].apply(lambda x: f"₹{x:,.2f}")
    display_data.columns = ["Date", "Description", "Amount", "Category"]
    st.dataframe(display_data, use_container_width=True, hide_index=True)
