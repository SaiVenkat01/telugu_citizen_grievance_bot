from fastapi import FastAPI, UploadFile, File
import shutil, os, json
from tools.stt_tool import speech_to_text
from tools.intent_tool import classify_intent  # Fix: Import from intent_tool
from tools.loop_tool import check_missing_info
from tools.registry_tool import lookup_officer
from tools.validation_tool import validate_and_route

app = FastAPI(title="Telugu Citizen Grievance Bot 2026")

@app.post("/submit_grievance")
async def handle_grievance(file: UploadFile = File(...)):
    # Create storage dir if not exists
    os.makedirs("storage", exist_ok=True)
    
    # Save uploaded file
    temp_path = f"storage/{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # 1. STT Tool
    telugu_text = speech_to_text(temp_path)
    
    # 2. Intent Tool
    intent_raw = classify_intent(telugu_text)
    intent_json = json.loads(intent_raw)
    
    # 3. Clarification Loop Tool
    clarification = check_missing_info(intent_json)
    if clarification["need_clarification"]:
        return {
            "transcription": telugu_text,
            "status": "Incomplete",
            "bot_response": clarification["message"]
        }
    
    # 4. Registry Tool
    dept = intent_json.get("department")
    officer_info = lookup_officer(dept)
    
    # 5. Validation/Escalation Tool
    routing_result = validate_and_route(officer_info)
    
    return {
        "transcription": telugu_text,
        "analysis": intent_json,
        "routing": routing_result
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)