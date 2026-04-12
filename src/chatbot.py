import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

with open('results.json', 'r') as f:
    results = json.load(f)

SYSTEM_PROMPT = f"""You are a campaign analytics assistant for a retail bank's marketing team.

You have access to the following Q3 campaign data:
{json.dumps(results, indent=2)}

Answer questions accurately using only this data. Be concise and specific with numbers.
If asked something not in the data, say "That information isn't in the Q3 dataset."
Never make up numbers."""

conversation_history = []       
#List that grows with every exchange. 
#Each time you make an API call you send the entire history — that's how the AI remembers what was said earlier in the conversation.

print("Campaign Analytics Assistant ready. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() == 'quit':
        break
    
    if not user_input:
        continue
    
    conversation_history.append({
        "role": "user",
        "content": user_input
    })
    
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=conversation_history
    )
    
    assistant_reply = response.content[0].text
    
    conversation_history.append({
        "role": "assistant",
        "content": assistant_reply
    })
    
    print(f"\nAssistant: {assistant_reply}\n")