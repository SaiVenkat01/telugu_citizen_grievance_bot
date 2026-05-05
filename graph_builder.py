import json
import ollama
from langgraph.graph import StateGraph, END
from state import GrievanceState
from database import OFFICER_REGISTRY, DEPARTMENTS
from tools.stt_tool import speech_to_text

# --- NODE 1: Whisper STT ---
def stt_node(state: GrievanceState):
    print("--- Tool 1: Processing Audio ---")
    text = speech_to_text(state["audio_path"])
    return {"transcription": text}

# --- NODE 2: Intent Classification (Ollama) ---
def classification_node(state: GrievanceState):
    print("--- Tool 2: Classifying Intent ---")
    prompt = f"Classify this Telugu grievance: {state['transcription']}. List of Depts: {DEPARTMENTS}. Return JSON: {{'department': '...', 'severity': '...'}}"
    response = ollama.generate(model="llama3", prompt=prompt, format="json")
    data = json.loads(response['response'])
    return {"department": data.get("department"), "severity": data.get("severity")}

# --- NODE 3: Context Validator (Logic Gate) ---
def validation_node(state: GrievanceState):
    print("--- Tool 3: Validating Context ---")
    # If the LLM failed to find a valid department
    if state["department"] not in DEPARTMENTS:
        return {"status": "invalid", "final_message": "దయచేసి మీ సమస్యను స్పష్టంగా వివరించండి. (Please clarify your issue.)"}
    return {"status": "valid"}

# --- NODE 4: Escalation & Routing Logic ---
def routing_node(state: GrievanceState):
    print("--- Tool 4 & 5: Escalation & Registry ---")
    dept = state["department"]
    officer = OFFICER_REGISTRY.get(dept)
    
    if not officer:
        return {"status": "escalated", "officer_assigned": "General Commissioner", "final_message": "Manual Triage required."}

    if officer["status"] == "On Leave":
        return {
            "status": "escalated", 
            "officer_assigned": "Zonal Head", 
            "final_message": f"Primary officer {officer['officer']} is on leave. Escalated to Zonal Head."
        }
    
    return {
        "status": "assigned", 
        "officer_assigned": officer["officer"], 
        "final_message": f"Assigned to {officer['officer']} ({officer['rank']})"
    }

# --- DEFINE THE GRAPH ---
workflow = StateGraph(GrievanceState)

# Add Nodes
workflow.add_node("stt", stt_node)
workflow.add_node("classifier", classification_node)
workflow.add_node("validator", validation_node)
workflow.add_node("router", routing_node)

# Build Edges
workflow.set_entry_point("stt")
workflow.add_edge("stt", "classifier")
workflow.add_edge("classifier", "validator")

# Conditional Edge: Verification Logic from your diagram
def decide_next_step(state):
    if state["status"] == "invalid":
        return "clarify"
    return "route"

workflow.add_conditional_edges(
    "validator",
    decide_next_step,
    {
        "clarify": END, # Becomes the Clarification Loop
        "route": "router"
    }
)

workflow.add_edge("router", END)

# Compile
app_graph = workflow.compile()