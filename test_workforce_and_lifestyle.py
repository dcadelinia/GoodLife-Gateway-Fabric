import pytest
from risk_underwriting.modal_risk_engine import ModalRiskEngine
from risk_underwriting.workforce_router import WorkforceReadinessMapper

@pytest.fixture
def engine():
    return ModalRiskEngine()

def test_everyday_household_septic_and_well_alert(engine):
    result = engine.evaluate_exposure(
        entity_id="HOME-SEPTIC-31707",
        profile_id="everyday_lifestyle",
        sub_sector="homeowner_household",
        spatial_telemetry={
            "wet_bulb_globe_temp_f": 76.0,
            "soil_saturation_pct": 89.0,
            "rainfall_24h_inches": 2.6,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert "HOUSEHOLD_SEPTIC_WELL_SATURATION" in codes
    assert result["gate_status"] == "HOLD_REVIEW"

def test_family_pets_and_gig_driver_alerts(engine):
    pet_result = engine.evaluate_exposure(
        entity_id="PARK-WALK-01",
        profile_id="everyday_lifestyle",
        sub_sector="family_pets_sports",
        spatial_telemetry={
            "wet_bulb_globe_temp_f": 87.0,
            "soil_saturation_pct": 40.0,
        },
    )
    assert [i["code"] for i in pet_result["triggered_impacts"]] == [
        "PAWS_AND_YOUTH_HEAT_RADIATION"
    ]

    gig_result = engine.evaluate_exposure(
        entity_id="GIG-ROUTE-19",
        profile_id="everyday_lifestyle",
        sub_sector="gig_driver_commuter",
        spatial_telemetry={
            "wet_bulb_globe_temp_f": 78.0,
            "soil_saturation_pct": 75.0,
            "clay_runoff_slick_detected": True,
        },
    )
    assert [i["code"] for i in gig_result["triggered_impacts"]] == [
        "GIG_DRIVER_RUNOFF_AND_CULVERT_ALERT"
    ]

def test_workforce_remote_ai_grid_and_commuter_alerts(engine):
    remote_result = engine.evaluate_exposure(
        entity_id="WORKER-AI-007",
        profile_id="workforce_job_markets",
        sub_sector="remote_ai_evaluator",
        spatial_telemetry={
            "corridor_congestion_index": 0.20,
            "wet_bulb_globe_temp_f": 85.0,
            "grid_capacity_margin_pct": 12.5,
        },
    )
    assert [i["code"] for i in remote_result["triggered_impacts"]] == [
        "REMOTE_AI_SHIFT_POWER_GRID_RISK"
    ]

def test_field_scout_credential_tiers():
    mapper = WorkforceReadinessMapper()

    tier1 = mapper.generate_field_scout_credential("ScoutA", verified_check_ins=2, corroborated_count=2)
    assert tier1["readiness_tier"] == "TIER_1_COMMUNITY_CONTRIBUTOR"

    tier2 = mapper.generate_field_scout_credential("ScoutB", verified_check_ins=6, corroborated_count=5)
    assert tier2["readiness_tier"] == "TIER_2_VERIFIED_NEIGHBOR_SCOUT"

    tier3 = mapper.generate_field_scout_credential("ScoutC", verified_check_ins=18, corroborated_count=15)
    assert tier3["readiness_tier"] == "TIER_3_CERTIFIED_FIELD_AUDITOR"
    assert len(tier3["eligible_work_tracks"]) == 3
