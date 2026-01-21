from app.services.n8n_service import trigger_n8n

def process_ghl_event(data):
    print("Received GHL data:", data)
    response = trigger_n8n(data)
    return {"status": "GHL processed", "automation": response}