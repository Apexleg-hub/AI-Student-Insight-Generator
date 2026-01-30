# Generative Insight Engine

import os
from dotenv import load_dotenv
from google import genai
#import time
#import random

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_insight(summary_text):
    prompt = f"""
    You are a data analyst.
    Analyze the dataset below and provide:
    - Key patterns
    - Interesting relationships
    - Possible explanations
    - 5 insights written clearly
    - Create a concise summary graph
        Dataset:
        {summary_text}
        """
   
    # Add delay to avoid hitting rate limits
    #time.sleep(2 + random.random())  # Wait 2-3 seconds
    

    response = client.models.generate_content(
        model="gemini-2.5-flash",  # Using a hypothetical model name
        contents=prompt,
        config={
            "temperature": 0.6
        }
    )

    return response.text