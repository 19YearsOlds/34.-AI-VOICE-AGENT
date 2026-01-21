from fastapi import APIRouter, Request
from app.services.ghl_service import process_ghl_event

router = APIRouter()

@router.post("/")
async def ghl_ebhook(request: Request):
    data = await request.json()
    return process_ghl_event(data)