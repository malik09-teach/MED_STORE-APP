# backend/app/api/v1/agent_routes.py
import json
from fastapi import APIRouter, Request, UploadFile, File
from pydantic import BaseModel
from langchain_core.messages import HumanMessage, ToolMessage

router = APIRouter(prefix="/agent", tags=["AI Copilot & Vision Rx"])


class ChatRequest(BaseModel):
    thread_id: str = "mart-session-1"
    mart_name: str = "Al-Shifa Medicos & Mart"
    message: str


@router.post("/chat")
async def chat_with_copilot(payload: ChatRequest, request: Request):
    graph = request.app.state.agent_graph
    config = {"configurable": {"thread_id": payload.thread_id}}

    result = await graph.ainvoke(
        {
            "messages": [HumanMessage(content=payload.message)],
            "mart_name": payload.mart_name,
            "action_cards": [],
        },
        config=config,
    )

    final_reply = result["messages"][-1].content
    action_cards = []

    # Extract structured product/expiry payloads from recent tool calls for Flutter 1-tap UI cards
    for msg in reversed(result["messages"][-4:]):
        if isinstance(msg, ToolMessage):
            try:
                data = json.loads(msg.content)
                if "substitutes" in data and data["substitutes"]:
                    for sub in data["substitutes"]:
                        action_cards.append({"type": "add_to_cart", "product": sub})
                elif "items" in data and data["items"]:
                    action_cards.append({"type": "open_expiry_tab", "count": data["count"]})
                elif "matches" in data and data["matches"]:
                    for m in data["matches"][:3]:
                        action_cards.append({"type": "add_to_cart", "product": m})
            except Exception:
                pass

    return {"reply": final_reply, "action_cards": action_cards}


@router.post("/vision/scan-rx")
async def scan_prescription_image(file: UploadFile = File(...)):
    # Connect OpenAI/Groq Vision OCR here; returns matched inventory IDs from scanned Rx
    _ = await file.read()
    return {
        "doctor": "Dr. Tariq Mahmood (MBBS, FCPS)",
        "rx_number": "Rx #8841",
        "matched_product_ids": ["med-3", "med-4", "med-6"],
        "auto_verified": True,
    }