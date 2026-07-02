# 💰 SpendWise AI – Personal Finance Tracker with AI Insights

## 🚀 Overview

SpendWise AI is an AI-powered personal finance tracking application that helps users analyze and understand their spending behavior from bank transaction data.

Users can upload transaction data as a CSV file, and the system automatically categorizes expenses, generates spending visualizations, calculates financial health metrics, and provides personalized AI-driven recommendations in plain English.

The application transforms raw financial data into meaningful insights that help users make smarter financial decisions.

Live Demo Link:https://spendwise-ai-wmyvrwckhydugje9jheboh.streamlit.app/

---

## ✨ Features

### 📂 CSV Transaction Upload

- Upload transaction history in CSV format
- Supports structured financial transaction datasets
- Automatically validates required columns

### 🤖 AI Transaction Categorization

- Automatically categorizes spending into categories such as:
  - Food
  - Rent
  - Transport
  - Entertainment
  - Shopping
  - Groceries
  - Utilities
  - Others

### 📊 Monthly Spending Dashboard

Displays:

- Total Income
- Total Expenses
- Net Savings
- Top Spending Category

### 📈 Spending Trends Visualization

- Interactive line charts showing spending patterns over time
- Helps users identify spending behavior and trends

### 🥧 Spending Breakdown Analysis

- Interactive pie chart for expense distribution
- Top spending categories visualization

### 🏥 Financial Health Score

Calculates a financial score based on:

- Income
- Savings ratio
- Spending behavior
- Expense patterns

Provides financial health status:

- Excellent
- Good
- Needs Improvement
- Poor

### 💡 Personalized AI Recommendations

- Generates spending insights in natural language
- Provides recommendations for improving financial habits

### 📄 PDF Report Export

Download complete financial reports including:

- Financial summary
- Spending highlights
- AI recommendations

### 🔄 Session State Management

- Prevents unnecessary recalculation
- Improves application responsiveness

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Uploads CSV] --> B[CSV Processing]
    B --> C[Transaction Validation]
    C --> D[AI Categorization]
    D --> E[Financial Calculations]
    E --> F[Dashboard Generation]
    F --> G[Charts & Visualizations]
    G --> H[Financial Health Score]
    H --> I[AI Insights]
    I --> J[PDF Report Generation]
```

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Data Processing
- Pandas

### Visualization
- Plotly

### AI Integration
- Groq API

### PDF Generation
- ReportLab

### State Management
- Streamlit Session State

### Programming Language
- Python

---

## 📂 Project Structure

```text
SpendWise-AI/

├── app.py
├── categorizer.py
├── insights.py
├── score.py
├── report.py
├── sample_transactions.csv
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## 🔄 Workflow

### Step 1: Upload Transaction CSV

Users upload transaction data containing:

- Date
- Description
- Amount

### Step 2: Transaction Processing

The application:

- Reads transaction data
- Validates required fields
- Cleans missing values

### Step 3: AI Categorization

The AI model categorizes each transaction automatically.

### Step 4: Financial Analysis

The application calculates:

- Income
- Expenses
- Savings
- Spending categories

### Step 5: Dashboard Generation

The dashboard displays:

- Financial metrics
- Pie charts
- Spending trends
- Top categories

### Step 6: Financial Health Assessment

A financial score is generated based on spending behavior.

### Step 7: Personalized Recommendations

AI generates financial advice and spending suggestions.

### Step 8: Export Report

Users can download a PDF report containing analysis and recommendations.

---

## 🎯 Example Use Cases

### Personal Budget Tracking

- Monitor monthly spending patterns
- Track savings and expenses

### Financial Planning

- Identify overspending categories
- Improve financial discipline

### Student Expense Management

- Analyze educational and lifestyle spending

### Smart Spending Decisions

- Receive AI-generated financial suggestions

---

## 🔒 AI Insight Strategy

The application follows a structured financial analysis pipeline:

- Processes uploaded transaction data
- Categorizes spending behavior
- Computes financial metrics
- Generates personalized recommendations
- Restricts analysis to uploaded transaction data only

This improves accuracy and provides meaningful financial guidance.

---

## 📈 Future Improvements

- Multi-user authentication
- Database integration
- Monthly budget goal tracking
- Email report generation
- Expense prediction using machine learning
- Recurring transaction detection
- Dark mode support
- Cloud database integration

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/AdityaSharma1325/SpendWise-AI.git
cd SpendWise-AI
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=YOUR_API_KEY
```

### 5. Run Application

```bash
streamlit run app.py
```

### 6. Open Browser

```text
https://spendwise-ai-wmyvrwckhydugje9jheboh.streamlit.app/
```

---

## 👨‍💻 Author

Your Name

Computer Science Student | AI & Software Development Enthusiast

Focused on:

- Generative AI
- Data Analytics
- Machine Learning
- Full Stack Development
- AI Applications

---

## ⭐ Key Learning Outcomes

This project demonstrates:

- Streamlit Application Development
- AI API Integration
- Data Cleaning & Processing
- Financial Data Analysis
- Session State Management
- Interactive Dashboard Development
- PDF Report Generation
- Data Visualization using Plotly
- Production-Oriented AI Application Design