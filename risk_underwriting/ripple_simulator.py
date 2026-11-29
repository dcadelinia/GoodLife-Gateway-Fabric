from typing import Dict, Any, List
from datetime import datetime, timezone

class DecisionRippleSimulator:
    """
    Forward-looking Multi-Scale Impact Engine for GoodLife Gateway Fabric™.
    Projects the cascading consequences of a proposed decision across
    Local, National, International, and Environmental layers before execution.
    """

    def simulate_decision_ripples(
        self,
        decision_id: str,
        action_type: str,
        scale_factor: float,
        baseline_telemetry: Dict[str, Any],
        mitigations_enabled: List[str] | None = None,
    ) -> Dict[str, Any]:
        """
        Models 4-tier ripple impacts (Local, National, International, Environmental)
        and calculates net resilience delta when mitigations (e.g., off_grid_power,
        closed_loop_water, permeable_grading) are applied.
        """
        mitigations = set(mitigations_enabled or [])
        clamped_scale = max(0.1, min(scale_factor, 10.0))

        # 1. Environmental Layer (Watershed, Aquifer & Thermal)
        water_draw_delta = round(12.0 * clamped_scale * (0.25 if "closed_loop_water" in mitigations else 1.0), 2)
        runoff_delta = round(15.0 * clamped_scale * (0.30 if "permeable_grading" in mitigations else 1.0), 2)
        env_net_score = round(max(0.0, 100.0 - (water_draw_delta + runoff_delta)), 1)

        # 2. Local Community Layer (Grid, Traffic & Workforce)
        grid_strain_delta = round(14.0 * clamped_scale * (0.10 if "off_grid_power" in mitigations else 1.0), 2)
        local_job_multiplier = round(4.5 * clamped_scale, 1)
        local_net_score = round(max(0.0, min(100.0, 75.0 + (local_job_multiplier * 1.5) - grid_strain_delta)), 1)

        # 3. National Supply & Corridor Layer
        freight_resilience_delta = round(6.0 * clamped_scale, 2)
        national_net_score = round(min(100.0, 70.0 + freight_resilience_delta), 1)

        # 4. International Trade & Circularity Layer
        global_supply_continuity = round(
            5.0 * clamped_scale * (1.5 if "circular_offtake" in mitigations else 1.0), 2
        )
        international_net_score = round(min(100.0, 68.0 + global_supply_continuity), 1)

        return {
            "decision_id": decision_id,
            "action_type": action_type,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "mitigations_applied": sorted(list(mitigations)),
            "ripple_layers": {
                "local_community": {
                    "resilience_score": local_net_score,
                    "grid_load_shift_pct": f"+{grid_strain_delta}%",
                    "estimated_local_jobs_impact": f"+{local_job_multiplier} indirect/direct roles",
                    "summary": "Off-grid mandate neutralizes local utility rate/capacity pressure."
                    if "off_grid_power" in mitigations
                    else "Adds measurable load to local substation and corridor traffic.",
                },
                "national_corridor": {
                    "resilience_score": national_net_score,
                    "corridor_throughput_shift_pct": f"+{freight_resilience_delta}%",
                    "summary": "Strengthens interstate logistics redundancy and regional supply stability.",
                },
                "international_trade": {
                    "resilience_score": international_net_score,
                    "supply_chain_independence_gain_pct": f"+{global_supply_continuity}%",
                    "summary": "Reduces single-source import vulnerability via circular domestic/transpacific routing.",
                },
                "environmental_ecosystem": {
                    "resilience_score": env_net_score,
                    "aquifer_drawdown_shift_pct": f"+{water_draw_delta}%",
                    "stormwater_runoff_shift_pct": f"+{runoff_delta}%",
                    "summary": "Closed-loop water and permeable grading protect regional aquifers and watersheds."
                    if {"closed_loop_water", "permeable_grading"}.issubset(mitigations)
                    else "Unmitigated footprint increases watershed runoff and aquifer draw.",
                },
            },
            "compliance_note": "Pre-fiduciary spatial simulation for comparative scenario planning only.",
  }
