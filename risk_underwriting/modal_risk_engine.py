import os
import yaml
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime, timezone


class ModalRiskEngine:
    """
    Unified, Profile-Driven Spatial Risk & Impact Engine for GoodLife Gateway Fabric™.
    Evaluates physical EarthTwin™ telemetry once and maps hazards to sector-specific
    thresholds (Transit, Banks/CRE, Corporations, Rodeos/Venues) without code duplication.
    """

    def __init__(self, profiles_dir: str | None = None):
        base_dir = Path(profiles_dir) if profiles_dir else Path(__file__).parent / "profiles"
        self.profiles: Dict[str, Dict[str, Any]] = {}
        if base_dir.exists():
            for file_path in base_dir.glob("*.yaml"):
                with open(file_path, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f)
                    if data and "profile_id" in data:
                        self.profiles[data["profile_id"]] = data

    def evaluate_exposure(
        self,
        entity_id: str,
        profile_id: str,
        sub_sector: str,
        spatial_telemetry: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Evaluates any asset, loan collateral, corporate campus, or live venue
        against its designated YAML risk profile.
        """
        if profile_id not in self.profiles:
            raise ValueError(f"Unknown risk profile '{profile_id}'. Available: {list(self.profiles.keys())}")

        profile = self.profiles[profile_id]
        risk_ceiling = profile.get("default_risk_ceiling", 0.75)

        base_score = self._compute_weighted_base(profile.get("base_metrics", {}), spatial_telemetry)
        triggered_impacts = self._evaluate_rules(profile.get("impact_rules", []), sub_sector, spatial_telemetry)

        impact_penalty = sum(item["severity_weight"] for item in triggered_impacts)
        composite_risk_score = min(round(base_score + impact_penalty, 4), 1.0)

        gate_status = "HOLD_REVIEW" if composite_risk_score >= risk_ceiling else "CLEAR"

        return {
            "entity_id": entity_id,
            "profile_id": profile_id,
            "sub_sector": sub_sector,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "base_hazard_score": round(base_score, 4),
            "composite_risk_score": composite_risk_score,
            "gate_status": gate_status,
            "triggered_impacts": triggered_impacts,
            "compliance_note": "Pre-fiduciary spatial decision support only; not a binding underwriting or legal determination.",
        }

    def _compute_weighted_base(self, base_metrics: Dict[str, Any], telemetry: Dict[str, Any]) -> float:
        score = 0.0
        for metric_key, cfg in base_metrics.items():
            raw_val = float(telemetry.get(metric_key, 0.0))
            max_ref = float(cfg.get("max_reference", 1.0))
            weight = float(cfg.get("weight", 0.0))
            normalized = min(raw_val / max_ref, 1.0)
            score += normalized * weight
        return min(score, 0.7)

    def _evaluate_rules(
        self, rules: List[Dict[str, Any]], sub_sector: str, telemetry: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        alerts = []
        for rule in rules:
            allowed_sectors = rule.get("applies_to", ["all"])
            if "all" not in allowed_sectors and sub_sector not in allowed_sectors:
                continue

            if self._conditions_met(rule.get("conditions", []), telemetry):
                alerts.append({
                    "code": rule["code"],
                    "issue": rule["issue"],
                    "severity_weight": float(rule["severity_weight"]),
                    "recommended_action": rule["recommended_action"],
                })
        return alerts

    def _conditions_met(self, conditions: List[Dict[str, Any]], telemetry: Dict[str, Any]) -> bool:
        for cond in conditions:
            val = telemetry.get(cond["field"])
            if val is None:
                return False
            op = cond["op"]
            target = cond["value"]
            if op == ">" and not (val > target):
                return False
            elif op == ">=" and not (val >= target):
                return False
            elif op == "<" and not (val < target):
                return False
            elif op == "==" and not (val == target):
                return False
      
        return True
