from typing import Dict, Any, List


class SecondaryLossDetector:
    """
    Correlates EarthTwin™ spatial layers with asset telemetry to flag
    secondary, cascading, and non-obvious infrastructure/environmental impacts.
    """

    def detect_cascading_impacts(
        self,
        modality: str,
        telemetry: Dict[str, Any],
        spatial_context: Dict[str, Any],
    ) -> List[Dict[str, Any]]:
        impacts: List[Dict[str, Any]] = []

        # Cross-modal hydrological check
        rainfall_24h_in = spatial_context.get("rainfall_24h_inches", 0.0)
        soil_saturation = spatial_context.get("soil_saturation_pct", 0.0)

        if modality == "auto":
            if rainfall_24h_in > 3.0 and soil_saturation > 85.0:
                impacts.append({
                    "code": "AUTO_SUBSURFACE_WASHOUT",
                    "issue": "Elevated risk of culvert collapse or sub-surface roadbed washout",
                    "severity_weight": 0.22,
                    "recommended_action": "Reroute corridor transit; flag undercarriage/suspension inspection",
                })
            if spatial_context.get("ag_runoff_alert", False):
                impacts.append({
                    "code": "AUTO_SURFACE_CONTAMINATION",
                    "issue": "Agricultural silt/chemical runoff reducing tire friction coefficient",
                    "severity_weight": 0.12,
                    "recommended_action": "Apply wet-braking distance multiplier to corridor risk score",
                })

        elif modality == "marine":
            if rainfall_24h_in > 4.0 or spatial_context.get("upstream_flood_stage", False):
                impacts.append({
                    "code": "MARINE_SUBMERGED_DEBRIS",
                    "issue": "Post-storm timber/debris field migration in riverine or coastal channel",
                    "severity_weight": 0.25,
                    "recommended_action": "Mandate sonar/low-wake transit advisory; flag prop/hull impact risk",
                })
            if spatial_context.get("harmful_algae_bloom", False):
                impacts.append({
                    "code": "MARINE_COOLING_INTAKE_FOULING",
                    "issue": "Bio-fouling and raw-water cooling intake blockage risk",
                    "severity_weight": 0.14,
                    "recommended_action": "Trigger strainer maintenance alert prior to long-haul dispatch",
                })

        elif modality == "aviation":
            if spatial_context.get("industrial_thermal_plume", False):
                impacts.append({
                    "code": "AIR_CONVECTIVE_TURBULENCE",
                    "issue": "Localized convective updrafts and particulate visibility degradation",
                    "severity_weight": 0.20,
                    "recommended_action": "Adjust low-altitude approach floor; check turbine intake particulate load",
                })
            if spatial_context.get("migratory_flyway_active", False):
                impacts.append({
                    "code": "AIR_BIRD_STRIKE_CORRIDOR",
                    "issue": "Peak seasonal avian migration intersecting departure/arrival vector",
                    "severity_weight": 0.18,
                    "recommended_action": "Issue pre-flight bird-strike telemetry advisory",
                })

        return
impacts
