import os
import argparse
import json

from dotenv import load_dotenv
from helpers import generate_content

from prompts import system_prompt

from call_functions import available_functions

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
    {"role": "system", "content": system_prompt },
    {"role": "user", "content": args.user_prompt},
]

# response = generate_content(client, messages)
response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
)

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    if response.usage :
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

message = response.choices[0].message
print(f"Response: {message.content}")
for tool_call in message.tool_calls:
    function_args = json.loads(tool_call.function.arguments or "{}")
    print(f"Calling function: {tool_call.function.name}({function_args})")
