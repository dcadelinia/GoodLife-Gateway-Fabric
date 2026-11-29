import pytest
from risk_underwriting.modal_risk_engine import ModalRiskEngine


@pytest.fixture
def engine():
    return ModalRiskEngine()


def test_profiles_loaded(engine):
    assert "transit_mobility" in engine.profiles
    assert "institutional_cre" in engine.profiles
    assert "live_events_ag" in engine.profiles


def test_auto_corridor_washout_triggers_hold(engine):
    result = engine.evaluate_exposure(
        entity_id="AUTO-FL-001",
        profile_id="transit_mobility",
        sub_sector="auto",
        spatial_telemetry={
            "corridor_congestion_index": 0.65,
            "environmental_severity_index": 0.80,
            "rainfall_24h_inches": 4.2,
            "soil_saturation_pct": 91.0,
            "ag_runoff_alert": True,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert "AUTO_SUBSURFACE_WASHOUT" in codes
    assert "AUTO_SURFACE_CONTAMINATION" in codes
    assert result["gate_status"] == "HOLD_REVIEW"


def test_marine_riverine_debris_detection(engine):
    result = engine.evaluate_exposure(
        entity_id="MAR-RV-204",
        profile_id="transit_mobility",
        sub_sector="marine",
        spatial_telemetry={
            "corridor_congestion_index": 0.30,
            "environmental_severity_index": 0.60,
            "upstream_flood_stage": True,
            "harmful_algae_bloom": False,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert codes == ["MARINE_SUBMERGED_DEBRIS"]
    assert result["composite_risk_score"] > result["base_hazard_score"]


def test_bank_ag_loan_collateral_hold(engine):
    result = engine.evaluate_exposure(
        entity_id="LOAN-SOWEGA-884",
        profile_id="institutional_cre",
        sub_sector="bank_ag_loan",
        spatial_telemetry={
            "soil_subsidence_mm": 22.0,
            "aquifer_drawdown_pct": 74.0,
            "lidar_flood_exposure": True,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert "BANK_COLLATERAL_FLOOD_SHIFT" in codes
    assert "AG_SOIL_SALINITY_DEGRADATION" in codes
    assert result["gate_status"] == "HOLD_REVIEW"


def test_corporate_campus_grid_contention(engine):
    result = engine.evaluate_exposure(
        entity_id="CORP-DC-09",
        profile_id="institutional_cre",
        sub_sector="corporate_campus",
        spatial_telemetry={
            "soil_subsidence_mm": 5.0,
            "aquifer_drawdown_pct": 20.0,
            "lidar_flood_exposure": False,
            "grid_capacity_margin_pct": 11.5,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert codes == ["CORP_GRID_THERMAL_CONTENTION"]


def test_rodeo_arena_and_livestock_safety_hold(engine):
    result = engine.evaluate_exposure(
        entity_id="EVENT-RODEO-012",
        profile_id="live_events_ag",
        sub_sector="rodeo",
        spatial_telemetry={
            "wet_bulb_globe_temp_f": 88.0,
            "soil_saturation_pct": 86.5,
            "emergency_lane_clearance_pct": 75.0,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert "RODEO_ARENA_FOOTING_HAZARD" in codes
    assert "LIVESTOCK_HEAT_STRESS_THRESHOLD" in codes
    assert "VENUE_EGRESS_BOTTLENECK" in codes
    assert result["gate_status"] =="HOLD_REVIEW"
def test_retail_cold_chain_and_traffic_alert(engine):
    result = engine.evaluate_exposure(
        entity_id="SHOP-MARKET-04",
        profile_id="retail_consumer_markets",
        sub_sector="restaurant_food_hall",
        spatial_telemetry={
            "corridor_congestion_index": 0.72,
            "environmental_severity_index": 0.65,
            "rainfall_24h_inches": 2.4,
            "grid_capacity_margin_pct": 14.0,
            "wet_bulb_globe_temp_f": 86.0,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert "RETAIL_FOOT_TRAFFIC_DISRUPTION" in codes
    assert "COLD_CHAIN_OUTAGE_EXPOSURE" in codes
    assert result["gate_status"] == "HOLD_REVIEW"

def test_residential_homebuyer_drainage_check(engine):
    result = engine.evaluate_exposure(
        entity_id="HOME-BUYER-31707",
        profile_id="retail_consumer_markets",
        sub_sector="residential_buyer",
        spatial_telemetry={
            "corridor_congestion_index": 0.20,
            "environmental_severity_index": 0.50,
            "soil_saturation_pct": 89.0,
            "lidar_flood_exposure": True,
        },
    )
    codes = [i["code"] for i in result["triggered_impacts"]]
    assert codes == ["RESIDENTIAL_LOT_DRAINAGE_ALERT"]
