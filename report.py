from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
)
from reportlab.lib.units import mm


def generate_pdf(
    total_income: float,
    total_expenses: float,
    net_savings: float,
    top_category: str,
    top_expenses: list,
    recommendations: list,
) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        topMargin=25 * mm,
        bottomMargin=20 * mm,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=22,
        leading=28,
        spaceAfter=4,
        textColor=colors.HexColor("#0d7c3f"),
    )
    subtitle_style = ParagraphStyle(
        "CustomSubtitle",
        parent=styles["Normal"],
        fontSize=11,
        leading=14,
        spaceAfter=16,
        textColor=colors.HexColor("#64748b"),
    )
    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontSize=14,
        leading=18,
        spaceBefore=14,
        spaceAfter=6,
        textColor=colors.HexColor("#0f172a"),
    )
    body_style = ParagraphStyle(
        "CustomBody",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        spaceAfter=4,
    )
    recommendation_style = ParagraphStyle(
        "CustomRecommendation",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        spaceAfter=6,
        leftIndent=12,
        textColor=colors.HexColor("#1e293b"),
    )

    elements = []

    elements.append(Paragraph("SpendWise AI Report", title_style))
    elements.append(Paragraph("Generated from your uploaded bank statement", subtitle_style))
    elements.append(Spacer(1, 4 * mm))

    elements.append(Paragraph("Financial Summary", heading_style))
    elements.append(Spacer(1, 2 * mm))

    summary_data = [
        ["Total Income", f"₹{total_income:,.0f}"],
        ["Total Expenses", f"₹{total_expenses:,.0f}"],
        ["Net Savings", f"₹{net_savings:,.0f}"],
        ["Top Spending Category", top_category],
    ]
    summary_table = Table(summary_data, colWidths=[140, 120])
    summary_table.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
                ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#334155")),
                ("TEXTCOLOR", (1, 0), (1, -1), colors.HexColor("#0f172a")),
                ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("LINEBELOW", (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
                ("LINEBELOW", (0, -1), (-1, -1), 0, colors.white),
            ]
        )
    )
    elements.append(summary_table)
    elements.append(Spacer(1, 6 * mm))

    elements.append(Paragraph("Top 5 Largest Expenses", heading_style))
    elements.append(Spacer(1, 2 * mm))

    top_header = [["#", "Date", "Description", "Category", "Amount"]]
    top_rows = []
    for i, row in enumerate(top_expenses, 1):
        top_rows.append(
            [
                str(i),
                str(row.get("date_formatted", "")),
                row.get("description", ""),
                row.get("category", ""),
                f"₹{row.get('amount', 0):,.0f}",
            ]
        )
    top_table_data = top_header + top_rows
    top_table = Table(top_table_data, colWidths=[20, 60, 180, 70, 60])

    header_color = colors.HexColor("#0d7c3f")
    even_row_color = colors.HexColor("#f8fafc")

    top_table_style = [
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("BACKGROUND", (0, 0), (-1, 0), header_color),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("ALIGN", (4, 0), (4, -1), "RIGHT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
    ]
    for i in range(1, len(top_table_data)):
        if i % 2 == 0:
            top_table_style.append(
                ("BACKGROUND", (0, i), (-1, i), even_row_color)
            )
    top_table.setStyle(TableStyle(top_table_style))
    elements.append(top_table)
    elements.append(Spacer(1, 6 * mm))

    elements.append(Paragraph("AI Recommendations", heading_style))
    elements.append(Spacer(1, 2 * mm))
    if recommendations:
        for rec in recommendations:
            clean = rec.replace("**", "").replace("*", "")
            elements.append(Paragraph(f"• {clean}", recommendation_style))
    else:
        elements.append(Paragraph("No recommendations available.", body_style))

    elements.append(Spacer(1, 10 * mm))
    elements.append(
        Paragraph(
            "Generated by SpendWise AI — Take control of your finances.",
            ParagraphStyle(
                "Footer",
                parent=styles["Normal"],
                fontSize=8,
                textColor=colors.HexColor("#94a3b8"),
                alignment=1,
            ),
        )
    )

    doc.build(elements)
    return buffer.getvalue()
