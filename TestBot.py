from groq import Groq

client = Groq(api_key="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")

response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    messages = [
        {
            "role": "user",
            "content":"Explain List in Python with an example."
        }
    ]
)

print(response)