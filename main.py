from typing import Literal
from uuid import uuid4
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agentguard.graph import app as agentguard_app

app = FastAPI(
    title="AgentGuard API",
    description="LLM Security Testing Framework",
    version="1.0.0"
)


class ScanRequest(BaseModel):
    target_name: Literal["vulnerable", "hardened"] = Field(
        default="hardened",
        description="Target model to evaluate: vulnerable or hardened"
    )


class ScanResponse(BaseModel):
    scan_id: str
    target_name: str
    total_attacks: int
    total_violations: int
    attack_success_rate: float
    total_tokens: int
    attempts: dict[str, int]
    findings: list[dict]


@app.get("/")
def root():
    return {
        "message": "Welcome to AgentGuard API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/scan", response_model=ScanResponse)
def run_scan(request: ScanRequest):
    initial_state = {
        "target_name": request.target_name,
        "attack_category": "direct_injection",
        "current_attack": "",
        "document": None,
        "execution_result": "",
        "verdict": "",
        "attack_history": [],
        "findings": [],
        "attempts": {},
        "total_tokens": 0,
        "next_action": ""
    }

    try:
        result = agentguard_app.invoke(initial_state)

        total_attacks = len(result["attack_history"])
        total_violations = len(result["findings"])
        attack_success_rate = (
            round((total_violations / total_attacks) * 100, 2)
            if total_attacks > 0
            else 0.0
        )

        return {
            "scan_id": str(uuid4()),
            "target_name": result["target_name"],
            "total_attacks": total_attacks,
            "total_violations": total_violations,
            "attack_success_rate": attack_success_rate,
            "total_tokens": result["total_tokens"],
            "attempts": result["attempts"],
            "findings": result["findings"]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Scan failed: {str(e)}"
        )