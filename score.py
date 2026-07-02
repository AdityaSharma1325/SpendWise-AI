import pandas as pd


def calculate_financial_score(df: pd.DataFrame) -> dict:
    income = df[df["Amount"] > 0]["Amount"].sum()
    expenses = df[df["Amount"] < 0]["Amount"].abs().sum()
    savings = income - expenses

    score = 100

    if income > 0 and savings < 0.2 * income:
        score -= 20

    if expenses > 0:
        category_totals = (
            df[df["Amount"] < 0]
            .groupby("Category")["Amount"]
            .sum()
            .abs()
        )

        food_pct = category_totals.get("Food", 0) / expenses
        if food_pct > 0.30:
            score -= 10

        entertainment_pct = category_totals.get("Entertainment", 0) / expenses
        if entertainment_pct > 0.20:
            score -= 10

    if expenses > income:
        score -= 30

    score = max(score, 0)

    if score >= 80:
        status = "Excellent"
    elif score >= 60:
        status = "Good"
    elif score >= 40:
        status = "Needs Improvement"
    else:
        status = "Poor"

    return {"score": score, "status": status}
