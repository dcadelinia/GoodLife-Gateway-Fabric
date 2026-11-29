import pytest
from risk_underwriting import ModalRiskEngine, AssetModality


@pytest.fixture
def risk_engine():
    return ModalRiskEngine(risk_ceiling=0.75)


def test_auto_subsurface_washout_triggers_hold(risk_engine):
    telemetry = {
        "speed_variance_index": 0.45,
        "lidar_road_grade_pct": 6.0,
    }
    spatial_context = {
        "rainfall_24h_inches": 4.2,
        "soil_saturation_pct": 91.0,
        "ag_runoff_alert": True,
    }

    result = risk_engine.evaluate_asset(
        asset_id="AUTO-FL-001",
        modality=AssetModality.AUTO,
        telemetry=telemetry,
        spatial_context=spatial_context,
    )

    assert result["modality"] == "auto"
    assert len(result["secondary_impacts"]) == 2
    assert result["composite_risk_score"] >= 0.75
    assert result["gate_status"] == "HOLD_REVIEW"


def test_marine_submerged_debris_detection(risk_engine):
    telemetry = {
        "wave_height_ft": 4.5,
        "keel_clearance_ft": 3.0,
    }
    spatial_context = {
        "rainfall_24h_inches": 5.1,
        "upstream_flood_stage": True,
        "harmful_algae_bloom": False,
    }

    result = risk_engine.evaluate_asset(
        asset_id="MAR-RV-204",
        modality=AssetModality.MARINE,
        telemetry=telemetry,
        spatial_context=spatial_context,
    )

    impact_codes = [i["code"] for i in result["secondary_impacts"]]
    assert "MARINE_SUBMERGED_DEBRIS" in impact_codes
    assert result["composite_risk_score"] > result["base_hazard_score"]


def test_aviation_clean_corridor_passes_gate(risk_engine):
    telemetry = {
        "low_alt_wind_shear_kts": 4.0,
        "visibility_miles": 10.0,
    }
    spatial_context = {
        "industrial_thermal_plume": False,
        "migratory_flyway_active": False,
    }

    result = risk_engine.evaluate_asset(
        asset_id="AIR-UAS-09",
        modality=AssetModality.AVIATION,
        telemetry=telemetry,
        spatial_context=spatial_context,
    )

    assert result["secondary_impacts"] ==
    assert result["gate_status"] == "CLEAR"
    assert result["composite_risk_score"] < 0.75
