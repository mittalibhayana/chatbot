import anthropic
import os

# Get the API key from environment variable
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    print("Error: ANTHROPIC_API_KEY environment variable not set")
    exit(1)

# Create the Anthropic client
client = anthropic.Anthropic(api_key=api_key)

# Make the API call
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Explain RAG (Retrieval-Augmented Generation) in 2 sentences."}
    ]
)

# Print the response
print("Claude's response:")
print(message.content[0].text)