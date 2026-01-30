

#Main Runner File
from load_data import load_students
from prepare_prompt import summarize_for_ai
from ai_story import generate_insight

df = load_students()
summary = summarize_for_ai(df)

insight = generate_insight(summary)

print("\nAI DATA INSIGHTS:\n")
print(insight)
