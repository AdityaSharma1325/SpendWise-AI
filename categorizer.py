import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

CATEGORIES = [
    "Food", "Transport", "Rent", "Utilities", "Entertainment",
    "Shopping", "Healthcare", "Education", "Salary", "Other"
]

CATEGORY_PROMPT = """You are a bank transaction categorizer. Categorize this description into one of:
Food, Transport, Rent, Utilities, Entertainment, Shopping, Healthcare, Education, Salary, Other.

Reply with ONLY the category name, nothing else.

Description: {description}"""


def categorize(description: str) -> str:
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": CATEGORY_PROMPT.format(description=description)}],
            temperature=0.1,
            max_tokens=10,
        )
        category = response.choices[0].message.content.strip()
        if category in CATEGORIES:
            return category
        return "Other"
    except Exception:
        return "Other"
