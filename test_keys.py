import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("BYBIT_API_KEY")
api_secret = os.getenv("BYBIT_API_SECRET")

print("--- Key Test Results ---")
print(f"API Key Found: {api_key}")
print(f"API Secret Found: {api_secret}")
print("------------------------")