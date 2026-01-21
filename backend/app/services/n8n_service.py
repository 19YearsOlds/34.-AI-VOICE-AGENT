import requests

def trigger_n8n(data):
    n8n_webhook = "http://n8n:5678/webhook/voice-flow"
    try:
        response = requests.post(n8n_webhook, json=data)
        return response.json()
    except Exception as e:
        return {"error": str(e)}