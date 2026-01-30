

What This Teaches You (Very Important)

You are learning the core structure of generative AI:

CSV → Pandas → Context Packaging → LLM → Human Insight

This is the same mechanism behind:

AI business analysts

AI research assistants

AI reporting tools

################################
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_insight(summary_text):
    prompt = f"""
You are a data analyst.
Analyze the dataset below and provide:
- Key patterns
- Interesting relationships
- Possible explanations
- 5 insights written clearly

Dataset:
{summary_text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.6
    )

    return response.choices[0].message.content

