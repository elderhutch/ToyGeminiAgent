import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import available_functions
from functions.call_function import call_function
import prompts


def model_loop():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("--max-iterations", type=int, default=5, help="Maximum iterations to prevent excessive token usage")
    parser.add_argument("--model", type=str, default="gemini-2.5-flash", help="Model to use (e.g., gemini-3-flash-preview, gemini-2.0-flash)")
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY environment variable not set.")
    
    client = genai.Client(api_key=api_key)
    
    # Keep looping until the model stops calling functions or max iterations reached
    for _ in range(args.max_iterations):
        gem_prompt = client.models.generate_content(
            model=args.model,
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=prompts.system_prompt)
        )
        
        if gem_prompt.usage_metadata is None:
            raise RuntimeError("Failed to get a response from the Gemini API.")
        
        # Add model response to messages
        messages.append(gem_prompt.candidates[0].content)
        
        # Check if there are function calls
        if hasattr(gem_prompt, 'function_calls') and gem_prompt.function_calls:
            for fc in gem_prompt.function_calls:
                print(f"Calling function: {fc.name}({fc.args})")
                results = call_function(fc, verbose=args.verbose)
                # Add function results to messages
                messages.append(results)
                
                part = results.parts[0].function_response.response
                if part is not None and "result" in part:
                    print(f"-> {part['result']}")
        else:
            # No more function calls, print the model's text response and exit
            if hasattr(gem_prompt, 'text') and gem_prompt.text:
                print(gem_prompt.text)
            break

