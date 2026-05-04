import requests
import os
import time
from dotenv import load_dotenv

load_dotenv()

# GitHub Configuration
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
REPO_OWNER = "ashisharyaa"
REPO_NAME = "ai-notification"

def trigger_github_action(message):
    url = f"https://github.com{REPO_OWNER}/{REPO_NAME}/dispatches"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    data = {
        "event_type": "ai_alert",
        "client_payload": {
            "message": message
        }
    }
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 204:
        print("Successfully triggered workflow!")
    else:
        print(f"Failed to trigger: {response.text}")

# --- AI Agent Logic ---
def run_agent():
    print("Agent is monitoring data...")
    # Simulate an AI deciding to notify
    time.sleep(2)
    alert_msg = "🚨 AI Agent Alert: Unusual activity detected in production!"
    
    print(f"Triggering notification: {alert_msg}")
    trigger_github_action(alert_msg)

if __name__ == "__main__":
    run_agent()
