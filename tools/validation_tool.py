# Tool 5: Officer Validation (Escalation Handling)
def validate_and_route(officer_data: dict):
    if not officer_data:
        return {"status": "Error", "action": "Manual Triage", "reason": "Department mismatch"}
    
    if officer_data["status"] != "Active":
        # Escalation Handling: If primary officer is unavailable, escalate to 'Senior Admin'
        return {
            "status": "Escalated",
            "assigned_to": "Zonal Commissioner",
            "note": f"Primary officer {officer_data['officer']} is {officer_data['status']}."
        }
    return {"status": "Assigned", "assigned_to": officer_data["officer"]}