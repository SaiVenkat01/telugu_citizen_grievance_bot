from database import OFFICER_REGISTRY

def lookup_officer(department: str):
    # Standardize lookup (trim and match case)
    return OFFICER_REGISTRY.get(department.strip(), None)