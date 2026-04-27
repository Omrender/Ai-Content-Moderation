# AI Content Moderation
Content moderation system using Azure Content Safety, Azure OpenAI (GPT), Azure Functions, and Streamlit.
## Architecture
- **Frontend**: Streamlit app for submitting text/images and viewing moderation results
- **Backend**: Azure Functions that orchestrate Azure Content Safety + GPT analysis
- **Azure Content Safety**: Detects harmful content (hate, violence, self-harm, sexual)
- **Azure OpenAI (GPT)**: Provides contextual explanation and suggested action
## Setup
### 1. Prerequisites
- Python 3.9+
- Azure subscription with:
 - Azure Content Safety resource
 - Azure OpenAI resource with a deployed GPT model
- Azure Functions Core Tools (`npm install -g azure-functions-core-tools@4`)
### 2. Environment Variables
Copy `.env` and fill in your keys:
```
CONTENT_SAFETY_ENDPOINT=https://<your-resource>.cognitiveservices.azure.com/
CONTENT_SAFETY_KEY=<your-key>
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com/
AZURE_OPENAI_KEY=<your-key>
AZURE_OPENAI_DEPLOYMENT=gpt-4o
```
### 3. Backend (Azure Functions)
```bash
cd backend
pip install -r requirements.txt
func start
```
### 4. Frontend (Streamlit)
```bash
pip install -r requirements.txt
cd frontend
streamlit run app.py
```
## API
### POST /api/moderateContent
**Request:**
```json
{
 "text": "Content to moderate",
 "analyze_with_gpt": true
}
```
**Response:**
```json
{
 "content_safety": {
 "hate": { "severity": 0, "label": "Safe" },
 "self_harm": { "severity": 0, "label": "Safe" },
 "sexual": { "severity": 0, "label": "Safe" },
 "violence": { "severity": 2, "label": "Low" }
 },
 "gpt_analysis": {
 "summary": "...",
 "suggested_action": "flag",
 "explanation": "..."
 },
 "flagged": true
}
``