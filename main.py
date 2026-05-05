from fastapi import FastAPI, UploadFile, File
from graph_builder import app_graph
import shutil
import os

app = FastAPI()

@app.post("/submit_grievance")
async def handle_grievance(file: UploadFile = File(...)):
    os.makedirs("storage", exist_ok=True)
    file_path = f"storage/{file.filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Initial State
    initial_state = {
        "audio_path": file_path,
        "transcription": "",
        "department": None,
        "severity": None,
        "retry_count": 0
    }

    # Execute the Graph
    final_output = app_graph.invoke(initial_state)

    return {
        "transcription": final_output["transcription"],
        "department": final_output["department"],
        "status": final_output["status"],
        "assignment": final_output.get("officer_assigned"),
        "bot_response": final_output["final_message"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)