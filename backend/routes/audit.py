from fastapi import APIRouter
from backend.schemas.requests import AuditRequest

from backend.services.business_logic import (
    create_audit_record,
    get_all_audit_records
)

router = APIRouter(
    prefix="/audit",
    tags=["Audit"]
)


# Create a new audit record
@router.post("/")
def create_audit(request: AuditRequest):

    record = create_audit_record(
        request.model_dump()
    )

    return {
        "success": True,
        "message": "Audit record created successfully",
        "record": record
    }


# Get all audit records
@router.get("/")
def get_audit_history():

    return {
        "success": True,
        "audit_records": get_all_audit_records()
    }