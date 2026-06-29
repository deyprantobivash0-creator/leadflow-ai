import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_outreach(company_info):

    prompt=f"""
    Create a professional personalized
    sales outreach email.

    Company Information:

    {company_info}

    Include:

    - Subject line
    - Greeting
    - Personalized email
    - Call to action
    """

    response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text