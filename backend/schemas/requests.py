from pydantic import BaseModel, Field
from typing import Optional


# ==========================================
# FORECASTING REQUEST
# ==========================================

class ForecastRequest(BaseModel):

    product_id: int = Field(gt=0)

    current_sales: float = Field(ge=0)

    growth_rate: float = Field(gt=0)


# ==========================================
# AI AGENT REQUEST
# ==========================================

class AgentRequest(BaseModel):

    agent_name: str = Field(min_length=1)

    task: str = Field(min_length=1)


# ==========================================
# AUDIT REQUEST
# ==========================================

class AuditRequest(BaseModel):

    action: str = Field(min_length=1)

    product_id: int = Field(gt=0)

    decision: str = Field(min_length=1)

    explanation: str = Field(min_length=1)

    status: Optional[str] = "Pending"