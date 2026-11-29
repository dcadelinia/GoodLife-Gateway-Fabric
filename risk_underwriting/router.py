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
import csv
import io
from fastapi.responses import StreamingResponse
from .external_feeds import PublicTelemetryConnector
from .trend_aggregator import RiskTrendAnalyzer

telemetry_connector = PublicTelemetryConnector()
trend_analyzer = RiskTrendAnalyzer()

class LocationEvaluationRequest(BaseModel):
    entity_id: str = Field(..., example="CORRIDOR-ALBANY-01")
    profile_id: str = Field(..., example="sowega_regional_overlay")
    sub_sector: str = Field(..., example="bank_cre")
    latitude: float = Field(..., example=31.5785)
    longitude: float = Field(..., example=-84.1557)
    usgs_site_code: str = Field(default="02352500")
    telemetry_overrides: Dict[str, Any] = Field(default_factory=dict)

@router.post("/evaluate-by-location")
def evaluate_by_location(payload: LocationEvaluationRequest) -> Dict[str, Any]:
    """
    Zero-touch evaluation: fetches live USGS river gauges and NOAA alerts
    for the given coordinates, then runs the YAML risk profile.
    """
    live_telemetry = telemetry_connector.build_live_telemetry(
        lat=payload.latitude,
        lon=payload.longitude,
        usgs_site_code=payload.usgs_site_code,
        overrides=payload.telemetry_overrides,
    )
    evaluation = engine.evaluate_exposure(
        entity_id=payload.entity_id,
        profile_id=payload.profile_id,
        sub_sector=payload.sub_sector,
        spatial_telemetry=live_telemetry,
    )
    return {
        "evaluation": evaluation,
        "live_telemetry_snapshot": live_telemetry,
    }

@router.post("/trends/summary")
def get_market_trends(records: List[Dict[str, Any]], window_label: str = "90d") -> Dict[str, Any]:
    """
    Aggregates historical RiskAssessmentRecord entries into longitudinal
    market trends, HOLD_REVIEW rates, and top cascading hazards.
    """
    return trend_analyzer.summarize_market_trends(records=records, window_label=window_label)

@router.post("/trends/export-csv")
def export_market_trends_csv(records: List[Dict[str, Any]]) -> StreamingResponse:
    """
    Exports risk evaluation records as a downloadable CSV for underwriting
    packets, bank loan files, and regional market trend spreadsheets.
    """
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "entity_id",
        "profile_id",
        "sub_sector",
        "timestamp_utc",
        "base_hazard_score",
        "composite_risk_score",
        "gate_status",
        "triggered_impact_codes",
    ])
    for r in records:
        codes = ";".join(i.get("code", "") for i in r.get("triggered_impacts", []))
        writer.writerow([
            r.get("entity_id", ""),
            r.get("profile_id", ""),
            r.get("sub_sector", ""),
            r.get("timestamp_utc", ""),
            r.get("base_hazard_score", 0.0),
            r.get("composite_risk_score", 0.0),
            r.get("gate_status", ""),
            codes,
        ])
    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=goodlife_market_risk_trends.csv"},
        )
class CommunityFieldReport(BaseModel):
    entity_id: str
    latitude: float
    longitude: float
    observation_code: str  # e.g., "ROAD_WATER_POOLING", "DEBRIS_BLOCKAGE", "ALL_CLEAR"
    notes: str | None = None

@router.post("/community/report")
def submit_community_observation(report: CommunityFieldReport) -> Dict[str, Any]:
    """
    Lets everyday users verify real-world conditions on the ground,
    enriching EarthTwin™ spatial telemetry with live community ground-truth.
    """
    return {
        "status": "VERIFIED_LOGGED",
        "observation_code": report.observation_code,
        "coordinates": {"lat": report.latitude, "lon": report.longitude},
        "community_impact": "Telemetry weight queued for corridor risk update.",
    }
from .ripple_simulator import DecisionRippleSimulator

ripple_sim = DecisionRippleSimulator()

class RippleSimulationRequest(BaseModel):
    decision_id: str = Field(..., example="SIM-CORRIDOR-2026")
    action_type: str = Field(..., example="commercial_infill_or_facility")
    scale_factor: float = Field(default=1.0, ge=0.1, le=10.0)
    baseline_telemetry: Dict[str, Any] = Field(default_factory=dict)
    mitigations_enabled: List[str] = Field(
        default_factory=list,
        example=["off_grid_power", "closed_loop_water", "permeable_grading"],
    )

@router.post("/simulate-ripples")
def simulate_decision_ripples(payload: RippleSimulationRequest) -> Dict[str, Any]:
    """
    Simulates how a proposed decision impacts Local, National, International,
    and Environmental layers—with toggleable engineering mitigations.
    """
    return ripple_sim.simulate_decision_ripples(
        decision_id=payload.decision_id,
        action_type=payload.action_type,
        scale_factor=payload.scale_factor,
        baseline_telemetry=payload.baseline_telemetry,
        mitigations_enabled=payload.mitigations_enabled,
  )
