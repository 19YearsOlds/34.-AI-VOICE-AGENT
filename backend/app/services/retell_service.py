from app.services.n8n_service import trigger_n8n
def process_retell_event(data):
    print("Received Retell data:", data)
    response = trigger_n8n(data)
    return {"status": "Retell processed", "automation": response}