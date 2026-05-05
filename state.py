from typing import TypedDict, Optional, Annotated
import operator

class GrievanceState(TypedDict):
    audio_path: str
    transcription: str
    department: Optional[str]
    severity: Optional[str]
    officer_assigned: Optional[str]
    status: Optional[str]  # "valid", "invalid", "escalated", "assigned"
    final_message: str
    retry_count: int