from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any, List
from .modal_risk_engine import ModalRiskEngine

router = APIRouter(prefix="/api/v1/risk", tags=["Multi-Sector Spatial Risk"])
engine = ModalRiskEngine()


class RiskEvaluationRequest(BaseModel):
    entity_id: str = Field(..., example="LOAN-SOWEGA-884")
    profile_id: str = Field(..., example="institutional_cre")
    sub_sector: str = Field(..., example="bank_ag_loan")
    spatial_telemetry: Dict[str, Any] = Field(
        ...,
        example={
            "soil_subsidence_mm": 18.0,
            "aquifer_drawdown_pct": 70.0,
            "lidar_flood_exposure": True,
        },
    )


class TriggeredImpact(BaseModel):
    code: str
    issue: str
    severity_weight: float
    recommended_action: str


class RiskEvaluationResponse(BaseModel):
    entity_id: str
    profile_id: str
    sub_sector: str
    timestamp_utc: str
    base_hazard_score: float
    composite_risk_score: float
    gate_status: str
    triggered_impacts: List[TriggeredImpact]
    compliance_note: str


@router.get("/profiles")
def list_risk_profiles() -> Dict[str, Any]:
    """Lists all loaded YAML risk profiles and their supported sub-sectors."""
    return {
        "available_profiles": {
            pid: {
                "description": cfg.get("description"),
                "default_risk_ceiling": cfg.get("default_risk_ceiling"),
                "rule_count": len(cfg.get("impact_rules", [])),
            }
            for pid, cfg in engine.profiles.items()
        }
    }


@router.post("/evaluate", response_model=RiskEvaluationResponse)
def evaluate_spatial_risk(payload: RiskEvaluationRequest) -> Dict[str, Any]:
    """
    Evaluates an insured asset, bank loan collateral, corporate campus,
    or live venue against EarthTwin™ spatial telemetry and YAML risk rules.
    """
    try:
        return engine.evaluate_exposure(
            entity_id=payload.entity_id,
            profile_id=payload.profile_id,
            sub_sector=payload.sub_sector,
            spatial_telemetry=payload.spatial_telemetry,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
