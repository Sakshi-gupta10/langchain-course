import os
import requests
from dotenv import load_dotenv

def check_openai_usage():
    # Load .env if present
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("❌ No API key found. Set OPENAI_API_KEY in .env or environment variables.")
    
    headers = {"Authorization": f"Bearer {api_key}"}

    # Subscription info (plan & quota)
    sub_url = "https://api.openai.com/v1/dashboard/billing/subscription"
    sub_resp = requests.get(sub_url, headers=headers).json()

    plan = sub_resp.get("plan", {}).get("title", "Unknown")
    quota = sub_resp.get("hard_limit_usd", 0)

    # Usage info (current billing cycle)
    usage_url = "https://api.openai.com/v1/dashboard/billing/usage"
    usage_resp = requests.get(usage_url, headers=headers).json()

    used_usd = usage_resp.get("total_usage", 0) / 100.0  # cents → dollars
    remaining = quota - used_usd if quota else None

    print("🔑 API Key Loaded")
    print(f"📋 Plan: {plan}")
    print(f"💳 Monthly quota: {quota} USD")
    print(f"📊 Used: {used_usd:.2f} USD")
    if remaining is not None:
        print(f"✅ Remaining: {remaining:.2f} USD")
    else:
        print("⚠️ Remaining quota could not be calculated (no quota info returned).")

# Run function
if __name__ == "__main__":
    check_openai_usage()
