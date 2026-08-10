import os
from openai import OpenAI
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class IntentExtraction(BaseModel):
    intent: str = Field(description="The main intent: 'order_status', 'invoice_request', or 'other'")
    order_id: str = Field(None, description="The order ID if mentioned, e.g., ORD-12345")
    confidence: float = Field(description="Confidence score between 0.0 and 1.0")
    requires_human: bool = Field(description="True if the request is complex, angry, or unusual")

def analyze_inquiry(customer_text: str) -> IntentExtraction:
    """Analyzes incoming text and extracts structured business data."""
    
    system_prompt = (
        "You are a B2B Customer Service AI for a packaging company. "
        "Extract the intent, relevant IDs, and determine if human intervention is needed. "
        "Flag for human review if the customer is upset or asks for a custom quote."
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Extract JSON matching the schema for: {customer_text}"}
        ],
        tools=[{
            "type": "function",
            "function": {
                "name": "extract_intent",
                "description": "Extracts intent from customer inquiry",
                "parameters": IntentExtraction.model_json_schema()
            }
        }],
        tool_choice={"type": "function", "function": {"name": "extract_intent"}}
    )
    
    raw_args = response.choices[0].message.tool_calls[0].function.arguments
    return IntentExtraction.model_validate_json(raw_args)
