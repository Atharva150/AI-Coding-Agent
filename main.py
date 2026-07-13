import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from functions.call_function import (
    available_functions,
    call_function,
)

load_dotenv()

api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError(
        "OPENROUTER_API_KEY not found. Please add it to your .env file."
    )

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument(
    "user_prompt",
    type=str,
    help="User prompt",
)
parser.add_argument(
    "--verbose",
    action="store_true",
    help="Enable verbose output",
)

args = parser.parse_args()

messages = [
    {
        "role": "system",
        "content": system_prompt,
    },
    {
        "role": "user",
        "content": args.user_prompt,
    },
]

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

for _ in range(20):

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        temperature=0,
    )

    if response.usage is None:
        raise RuntimeError(
            "No usage information returned from the API."
        )

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message

    # Save the assistant's response
    messages.append(message)

    # Did the model request tool calls?
    if message.tool_calls:

        for tool_call in message.tool_calls:

            result_message = call_function(
                tool_call,
                args.verbose,
            )

            if not result_message["content"]:
                raise RuntimeError(
                    "Function returned no content."
                )

            if args.verbose:
                print(f"-> {result_message['content']}")

            # Save the tool result so the model can use it
            messages.append(result_message)

        # Ask the model again with the new tool results
        continue

    # No tool calls means the model has a final answer
    print("Final response:")
    print(message.content)
    break

else:
    print(
        "Error: Agent reached the maximum number "
        "of iterations without producing a final response."
    )
    raise SystemExit(1)