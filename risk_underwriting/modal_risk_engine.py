from enum import Enum
from typing import Dict, Any, List
from datetime import datetime, timezone
from .secondary_loss_detector import SecondaryLossDetector


class AssetModality(str, Enum):
    AUTO = "auto"
    MARINE = "marine"
    AVIATION = "aviation"


class ModalRiskEngine:
    """
    Pre-Underwriting & Spatial Impact Engine for GoodLife Gateway Fabric™.
    Evaluates primary telemetry and secondary environmental/infrastructure hazards.
    """

    def __init__(self, risk_ceiling: float = 0.75):
        self.risk_ceiling = risk_ceiling
        self.impact_detector = SecondaryLossDetector()

    def evaluate_asset(
        self,
        asset_id: str,
        modality: AssetModality,
        telemetry: Dict[str, Any],
        spatial_context: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Generates an audit-ready risk assessment vector for an insured asset.
        """
        base_score = self._calculate_base_hazard(modality, telemetry)
        secondary_impacts = self.impact_detector.detect_cascading_impacts(
            modality=modality.value,
            telemetry=telemetry,
            spatial_context=spatial_context,
        )

        # Compound risk adjustment from secondary/hidden impacts
        impact_penalty = sum(item["severity_weight"] for item in secondary_impacts)
        composite_risk_score = min(round(base_score + impact_penalty, 4), 1.0)

        gate_status = (
            "HOLD_REVIEW" if composite_risk_score >= self.risk_ceiling else "CLEAR"
        )

        return {
            "asset_id": asset_id,
            "modality": modality.value,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "base_hazard_score": round(base_score, 4),
            "composite_risk_score": composite_risk_score,
            "gate_status": gate_status,
            "secondary_impacts": secondary_impacts,
            "compliance_note": "Pre-fiduciary spatial decision support only; not a binding actuarial determination.",
        }

    def _calculate_base_hazard(
        self, modality: AssetModality, telemetry: Dict[str, Any]
    ) -> float:
        if modality == AssetModality.AUTO:
            speed_variance = telemetry.get("speed_variance_index", 0.1)
            road_grade = telemetry.get("lidar_road_grade_pct", 0.0) / 100.0
            return min((speed_variance * 0.6) + (road_grade * 0.4), 0.7)

        if modality == AssetModality.MARINE:
            wave_height_ft = telemetry.get("wave_height_ft", 1.0)
            water_depth_margin_ft = max(telemetry.get("keel_clearance_ft", 10.0), 0.5)
            return min((wave_height_ft / 15.0) + (1.0 / water_depth_margin_ft) * 0.2, 0.7)

        if modality == AssetModality.AVIATION:
            wind_shear_kts = telemetry.get("low_alt_wind_shear_kts", 5.0)
            visibility_miles = max(telemetry.get("visibility_miles", 10.0), 0.25)
            return min((wind_shear_kts / 40.0) + (1.0 / visibility_miles) * 0.15, 0.7)

     return 0.1
