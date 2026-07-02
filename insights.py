import pandas as pd


def get_insights(df: pd.DataFrame) -> list[str]:
    expenses = df[df["Amount"] < 0].copy()
    if expenses.empty:
        return ["No spending data available to analyze."]

    expenses["Amount"] = expenses["Amount"].abs()
    total = expenses["Amount"].sum()
    category_totals = expenses.groupby("Category")["Amount"].sum()

    insights = []

    top_cat = category_totals.idxmax()
    top_pct = round((category_totals[top_cat] / total) * 100, 1)
    insights.append(
        f"Your biggest spending category is **{top_cat}** — "
        f"₹{category_totals[top_cat]:,.0f} ({top_pct}% of expenses)."
    )

    if "Rent" in category_totals:
        rent_pct = round((category_totals["Rent"] / total) * 100, 1)
        if rent_pct > 30:
            insights.append(
                f"Rent is **{rent_pct}%** of your spending (₹{category_totals['Rent']:,.0f}). "
                "Consider finding ways to reduce this."
            )
        else:
            insights.append(
                f"Rent is **{rent_pct}%** of spending — within a healthy range."
            )

    if "Food" in category_totals:
        food_pct = round((category_totals["Food"] / total) * 100, 1)
        if food_pct > 25:
            insights.append(
                f"Food makes up **{food_pct}%** of expenses (₹{category_totals['Food']:,.0f}). "
                "Try meal prepping to save more."
            )
        else:
            insights.append(
                f"Food spending is balanced at **{food_pct}%** of total."
            )

    if "Transport" in category_totals:
        transport_cost = category_totals["Transport"]
        if transport_cost > 3000:
            insights.append(
                f"Transport costs ₹{transport_cost:,.0f}. "
                "Public transport or carpooling could help cut this down."
            )
        else:
            insights.append(
                f"Transport costs are well managed at ₹{transport_cost:,.0f}."
            )

    if "Entertainment" in category_totals:
        ent_pct = round((category_totals["Entertainment"] / total) * 100, 1)
        if ent_pct > 15:
            insights.append(
                f"Entertainment is **{ent_pct}%** (₹{category_totals['Entertainment']:,.0f}). "
                "Look for free or cheaper alternatives."
            )
        else:
            insights.append(
                f"Entertainment spending is reasonable at **{ent_pct}%**."
            )

    if "Shopping" in category_totals:
        shop_pct = round((category_totals["Shopping"] / total) * 100, 1)
        if shop_pct > 20:
            insights.append(
                f"Shopping takes **{shop_pct}%** (₹{category_totals['Shopping']:,.0f}). "
                "Try a 24-hour wait rule before buying."
            )
        else:
            insights.append(
                f"Shopping is under control at **{shop_pct}%** of expenses."
            )

    if "Healthcare" in category_totals:
        insights.append(
            f"Healthcare spending: ₹{category_totals['Healthcare']:,.0f}. "
            "Stay healthy — it saves money too!"
        )

    if "Education" in category_totals:
        insights.append(
            f"You invested ₹{category_totals['Education']:,.0f} in education. "
            "Great choice for long-term growth."
        )

    df_sorted = expenses.sort_values("Amount", ascending=False)
    if len(df_sorted) >= 3:
        top3 = df_sorted.head(3)
        insight_parts = []
        for _, row in top3.iterrows():
            insight_parts.append(
                f"{row['Description']} (₹{row['Amount']:,.0f})"
            )
        insights.append(
            "Your top 3 transactions: " + ", ".join(insight_parts) + "."
        )

    return insights
