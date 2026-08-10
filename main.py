from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from ai_service import analyze_inquiry
from hubspot_service import get_order_status

app = FastAPI(title="B2B AI Service Assistant")

class WebhookPayload(BaseModel):
    customer_email: str
    message_body: str

@app.post("/webhook/process-inquiry")
async def process_inquiry(payload: WebhookPayload):
    try:
        # 1. AI extracts structured intent
        analysis = analyze_inquiry(payload.message_body)
        
        # 2. Human-in-the-loop routing
        if analysis.requires_human or analysis.confidence < 0.8:
            return {
                "action": "escalate_to_human",
                "reason": "Low confidence or complex request flagged by AI.",
                "extracted_data": analysis.model_dump()
            }

        # 3. Automated Business Logic
        if analysis.intent == "order_status" and analysis.order_id:
            crm_data = get_order_status(analysis.order_id)
            
            if "error" in crm_data:
                return {"action": "escalate_to_human", "reason": "Order ID not found"}
            
            return {
                "action": "draft_automated_reply",
                "crm_data": crm_data,
                "draft_message": f"Your order {analysis.order_id} is currently: {crm_data['status']}."
            }
            
        return {
            "action": "escalate_to_human",
            "reason": "Intent recognized but no automated workflow exists yet."
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
