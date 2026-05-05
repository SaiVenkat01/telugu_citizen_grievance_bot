def check_missing_info(data: dict):
    # Agentic logic: If the intent tool didn't find a department or details are too short
    if not data.get("department") or len(data.get("summary", "")) < 10:
        return {"need_clarification": True, "message": "దయచేసి మీ ఫిర్యాదు గురించి మరిన్ని వివరాలు ఇవ్వండి (Please provide more details)."}
    return {"need_clarification": False}