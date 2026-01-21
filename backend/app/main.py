from fastapi import FastAPI
from app.routes import retell_webhook, ghl_webhook

app = FastAPI()

app.include_router(retell_webhook.router, prefix="/webhook/retell")
app.include_router(ghl_webhook.router, prefix="/webhook/ghl")