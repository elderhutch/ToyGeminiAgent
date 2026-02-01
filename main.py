import os
from dotenv import load_dotenv
from model_loop import model_loop

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not set.")

def main():
    model_loop()

if __name__ == "__main__":
    main()
