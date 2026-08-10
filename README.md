# B2B AI Service Assistant Workflow

A production-ready MVP demonstrating how to automate B2B customer service inquiries using Large Language Models, structured outputs, and API integrations. 

## Business Problem Solved
Customer service teams often spend hours manually reading emails to extract order numbers and looking up statuses in ERP/CRM systems like HubSpot. This microservice acts as an intelligent router between incoming messages (via Make.com/Zapier) and backend systems.

## Architecture
1. **Ingestion:** A FastAPI webhook receives the raw customer message.
2. **AI Processing:** OpenAI's API (using strictly typed Tool Calling via Pydantic) extracts the core intent (e.g., `order_status`) and relevant entities (e.g., `Order ID`).
3. **System Integration:** Based on the extracted intent, the service queries the CRM/ERP (mocked HubSpot module) for real-time data.
4. **Human-in-the-loop (HITL):** The LLM outputs a confidence score and a `requires_human` flag. If the customer is upset, or the data is missing, the workflow automatically routes the ticket to a human agent.

## Tech Stack
* **Backend:** Python, FastAPI
* **AI/LLM:** OpenAI API, Pydantic (Structured Outputs)
* **Integration:** Designed for Make.com / HubSpot CRM
* **Deployment:** Dockerized and ready for cloud deployment

## How to Run Locally (Docker)
1. Add your OpenAI API Key to the `.env` file.
2. Run `docker-compose up --build`
3. Send a POST request to `http://localhost:8000/webhook/process-inquiry`
