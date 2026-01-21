from fastapi import APIRouter, Request
from app.services.retell_service import process_retell_event

router = APIRouter()

@router.post("/")
async def retell_webhook(request: Request):
    data = await request.json()
    return process_retell_event(data)