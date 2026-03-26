import anthropic
from dotenv import load_dotenv

# Load your .env file
load_dotenv()

# Create the client
client = anthropic.Anthropic()

# Send your first message to Claude
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello Claude! I am Raymond, a developer from Indonesia learning AI engineering. Say hi back in one sentence."}
    ]
)

print(message.content[0].text)