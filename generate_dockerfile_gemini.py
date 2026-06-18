import google.generativeai as genai
import os

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

PROMPT = """
ONLY generate a Dockerfile for {language}.

Rules:
- Return ONLY Dockerfile code.
- No explanations.
- No markdown.
- No comments outside Dockerfile.
- No introductory text.
"""

language = input("Enter Programming Language: ")

response = model.generate_content(
    PROMPT.format(language=language)
)

print("\nGenerated Dockerfile:\n")
print(response.text)