import argparse
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
loop_count = 0

for loop_iteration in range(20):
    loop_count = loop_iteration

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions],
                                        system_instruction=system_prompt),
    )

    if response.candidates != None:

        for candidate in response.candidates:
            messages.append(candidate.content)

    metadata = response.usage_metadata

    if metadata != None and args.verbose:
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")

    if response.function_calls != None:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)
            if function_call_result.parts == None:
                raise Exception("Missing parts from function call result.")
            elif function_call_result.parts[0].function_response == None:
                raise Exception("Missing function response from function call result.")
            elif function_call_result.parts[0].function_response.response == None:
                raise Exception("Missing response from function call result.")
            
            function_results = [function_call_result.parts[0]]
            messages.append(types.Content(role="user", parts=function_call_result.parts))
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        print(response.text)
        break


if loop_count >= 19:
    print("Reached the maximum number of iterations.")
    sys.exit(1)