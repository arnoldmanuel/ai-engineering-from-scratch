import os

import anthropic
from dotenv import load_dotenv

load_dotenv()

def main(): 
    client = anthropic.Anthropic()

    MODEL = os.environ.get("LLM_Model", "claude-sonnet-5")

    response = client.messages.create(
            model=MODEL,
            max_tokens=256,
            messages=[{"role": "user", "content": "What is a neural network in one sentence"}]
            )

    for block in response.content:
        if block.type == "text":
            print(block)

if __name__ == "__main__":
    main()
