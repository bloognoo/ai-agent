import os
import argparse

from dotenv import load_dotenv
from helpers import generate_content

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

messages = [
    {"role": "user", "content": args.user_prompt},
]

response = generate_content(client, messages)

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    if response.usage :
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
print(f"Response: {response.choices[0].message.content}")

