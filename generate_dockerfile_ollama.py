import ollama

PROMPT = """
ONLY Generate an ideal Dockerfile for {language} with best practices.
Do not provide any explanation.
Include:
- Base image
- Installing dependencies
- Setting working directory
- Adding source code
- Running the application
"""

language = input("Enter Programming Language: ")

response = ollama.chat(
    model='llama3.2:1b',
    messages=[
        {
            'role': 'user',
            'content': PROMPT.format(language=language)
        }
    ]
)

print("\nGenerated Dockerfile:\n")
print(response['message']['content'])