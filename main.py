import os, sys, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function



def main():
    print("Hello from llmagent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API key not found")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)
    for i in range (0, 20):
        response = client.models.generate_content(model='gemini-2.5-flash',
                                                contents=messages,
                                                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),)
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if response.usage_metadata is None:
            raise RuntimeError("No response usage data, possible failed API call")
        if response.candidates:
            for item in response.candidates:
                messages.append(item.content)
        function_results = []
        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    return Exception(f"{function_call} has an empty parts list")
                call_function_response = function_call_result.parts[0].function_response 
                if not call_function_response:
                    return Exception(f"Function call response is None")
                if not call_function_response.response:
                    return Exception(f"Response field is empty")
                function_results.append(function_call_result.parts[0])
        else: 
            print(response.text)
            break
        messages.append(types.Content(role="user", parts=function_results))
        if i == 19 and not response.text:
            print("---Maxiumum iterations reached, could not generate a response---")
            sys.exit(1)

        if args.verbose:
            print(f"-> {call_function_response.response}")

        

if __name__ == "__main__":
    main()
