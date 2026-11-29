from typing import Dict, Any, List
from datetime import datetime, timezone

class DecisionRippleSimulator:
    """
    Forward-looking 5-Ring Multi-Scale Impact Engine for GoodLife Gateway Fabric™.
    Projects cascading consequences across Citizen/Household Dynamics, Local Infrastructure,
    National Corridors, International Trade, and Environmental Ecosystems.
    """

    def simulate_decision_ripples(
        self,
        decision_id: str,
        action_type: str,
        scale_factor: float,
        baseline_telemetry: Dict[str, Any],
        mitigations_enabled: List[str] | None = None,
        citizen_participation_rate_pct: float = 25.0,
    ) -> Dict[str, Any]:
        """
        Models 5-tier ripple impacts including direct Community Citizen effects
        and collective grassroots participation multipliers.
        """
        mitigations = set(mitigations_enabled or [])
        clamped_scale = max(0.1, min(scale_factor, 10.0))
        citizen_factor = max(0.0, min(citizen_participation_rate_pct, 100.0)) / 100.0

        # Citizen Mobilization Multiplier (everyday check-ins, local spending & stewardship)
        citizen_resilience_boost = round(citizen_factor * 18.0, 1)

        # 1. Community Citizen & Household Layer (Cost of living, foot traffic, trust & safety)
        household_utility_pressure = round(
            10.0 * clamped_scale * (0.15 if "off_grid_power" in mitigations else 1.0), 1
        )
        neighborhood_wealth_retention = round(
            (8.0 * clamped_scale if "local_hiring_and_sourcing" in mitigations else 2.0)
            + (citizen_factor * 12.0),
            1,
        )
        citizen_net_score = round(
            max(0.0, min(100.0, 72.0 + neighborhood_wealth_retention + citizen_resilience_boost - household_utility_pressure)),
            1,
        )

        # 2. Environmental Layer (Watershed, Aquifer & Thermal)
        water_draw_delta = round(
            12.0 * clamped_scale * (0.25 if "closed_loop_water" in mitigations else 1.0), 2
        )
        runoff_delta = round(
            15.0 * clamped_scale * (0.30 if "permeable_grading" in mitigations else 1.0), 2
        )
        # Citizen conservation & ground-truth reporting reduces environmental blind spots
        env_net_score = round(
            max(0.0, min(100.0, 100.0 - (water_draw_delta + runoff_delta) + (citizen_factor * 8.0))),
            1,
        )

        # 3. Local Infrastructure & Main Street Layer
        grid_strain_delta = round(
            14.0 * clamped_scale * (0.10 if "off_grid_power" in mitigations else 1.0), 2
        )
        local_job_multiplier = round(4.5 * clamped_scale, 1)
        local_net_score = round(
            max(0.0, min(100.0, 75.0 + (local_job_multiplier * 1.5) + (citizen_factor * 6.0) - grid_strain_delta)),
            1,
        )

        # 4. National Supply & Corridor Layer
        freight_resilience_delta = round(6.0 * clamped_scale + (citizen_factor * 4.0), 2)
        national_net_score = round(min(100.0, 70.0 + freight_resilience_delta), 1)

        # 5. International Trade & Circularity Layer
        global_supply_continuity = round(
            5.0 * clamped_scale * (1.5 if "circular_offtake" in mitigations else 1.0), 2
        )
        international_net_score = round(min(100.0, 68.0 + global_supply_continuity), 1)

        return {
            "decision_id": decision_id,
            "action_type": action_type,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "citizen_participation_rate_pct": round(citizen_factor * 100.0, 1),
            "mitigations_applied": sorted(list(mitigations)),
            "ripple_layers": {
                "community_citizens": {
                    "resilience_score": citizen_net_score,
                    "household_cost_pressure_shift": f"+{household_utility_pressure}%",
                    "neighborhood_wealth_retention_gain": f"+{neighborhood_wealth_retention}%",
                    "citizen_ground_truth_boost": f"+{citizen_resilience_boost} pts",
                    "summary": (
                        "High citizen check-in participation and local sourcing keep dollars in the neighborhood and speed up hazard warnings."
                        if citizen_factor >= 0.4 or "local_hiring_and_sourcing" in mitigations
                        else "Low citizen engagement leaves households exposed to utility rate pressure and delayed hazard alerts."
                    ),
                },
                "local_infrastructure": {
                    "resilience_score": local_net_score,
                    "grid_load_shift_pct": f"+{grid_strain_delta}%",
                    "estimated_local_jobs_impact": f"+{local_job_multiplier} indirect/direct roles",
                    "summary": "Off-grid power and active citizen corridor scouts stabilize local roads and utilities."
                    if "off_grid_power" in mitigations
                    else "Adds measurable load to local substation and corridor traffic.",
                },
                "national_corridor": {
                    "resilience_score": national_net_score,
                    "corridor_throughput_shift_pct": f"+{freight_resilience_delta}%",
                    "summary": "Citizen-verified corridor alerts reduce interstate freight delays and regional supply bottlenecks.",
                },
                "international_trade": {
                    "resilience_score": international_net_score,
                    "supply_chain_independence_gain_pct": f"+{global_supply_continuity}%",
                    "summary": "Localized circular production lowers foreign supply-chain disruption risk.",
                },
                "environmental_ecosystem": {
                    "resilience_score": env_net_score,
                    "aquifer_drawdown_shift_pct": f"+{water_draw_delta}%",
                    "stormwater_runoff_shift_pct": f"+{runoff_delta}%",
                    "summary": "Closed-loop water, permeable grading, and citizen runoff reporting protect watersheds and aquifers.",
                },
            },
            "compliance_note": "Pre-fiduciary spatial and community impact simulation for comparative scenario planning only.",
}
