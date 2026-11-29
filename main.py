import importlib.util
import logging
import os
import sys
import threading
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from autonomous_daemon import start_background_daemon
from orchestrator import MultiAgentOrchestrator
from vbe import verify_safety_gate
from risk_underwriting.router import router as risk_router


def _load_module(module_name: str, file_path: str):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module {module_name} from {file_path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = mod
    spec.loader.exec_module(mod)
    return mod


rights_mod = _load_module("rights_unbundler", str(Path("asset-defense/rights_unbundler.py")))
title_mod = _load_module("title_clearance", str(Path("asset-defense/title_clearance.py")))
insur_mod = _load_module("insurtech_dividend", str(Path("asset-defense/insurtech_dividend.py")))

from cognitive_layer.botanical_valuator import BotanicalValuationEngine, SOWEGA_BOTANICAL_CATALOG
from cognitive_layer.ecosystem_credits import EcosystemCreditCalculator
from cognitive_layer.supply_chain_matcher import LocalToGlobalMarketMatcher
from cognitive_layer.commercial_infill_optimizer import CommercialPropertyOptimizer, CommercialZoneType
from cognitive_layer.global_pattern_adapter import GlobalSpatialPatternAdapter
from cognitive_layer.sector_global_matrix import MultiSectorGlobalAdapter, InstitutionalSector
from cognitive_layer.tech_market_matcher import TechMarketOpportunityMatcher
from cognitive_layer.biothermal_symbiosis import BioThermalSymbiosisEngine
from compliance_research import SuccessionLiquidityStressTester

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("goodlife.control_plane")

stop_event = threading.Event()
orchestrator = MultiAgentOrchestrator()


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing GoodLife Gateway Fabric™ Autonomous Control Plane...")
    daemon_thread = threading.Thread(
        target=start_background_daemon,
        args=(stop_event,),
        daemon=True,
        name="autonomous-control-daemon",
    )
    daemon_thread.start()
    yield
    logger.info("Shutting down GoodLife Gateway Fabric™ Control Plane...")
    stop_event.set()
    daemon_thread.join(timeout=5)


app = FastAPI(
    title="GoodLife Gateway Fabric™ — Unified Pre-Fiduciary Spatial Control Plane",
    description="Multi-Sector Spatial Risk, Live Telemetry, 5-Ring Ripple Simulator & Asset Defense (OSAS-1™)",
    version="2.0.0",
    lifespan=lifespan,
)

app.include_router(risk_router)


class CoordinationPayload(BaseModel):
    corridor_id: str = Field(..., description="Unique spatial corridor identifier")
    asset_class: str = Field(..., description="Target infrastructure or parcel class")
    telemetry: Dict[str, Any] = Field(default_factory=dict)


class UnifiedParcelAuditRequest(BaseModel):
    parcel_id: str
    acreage: float = Field(..., gt=0)
    local_zoning_code: str = "AG"
    soil_ph: float = 6.2
    hydrology_index: float = 0.55
    title_status: str = "clear_fee_simple"
    heir_count: int = 1
    corridor_adjacent: bool = False
    forested_acres: float = 0.0
    wetland_riparian_acres: float = 0.0
    native_meadow_acres: float = 0.0
    vacant_commercial_sqft: float = 0.0
    total_commercial_sqft: float = 0.0
    excess_parking_sqft: float = 0.0
    rooftop_sqft: float = 0.0
    off_grid_energy_capable: bool = True
    appraised_land_value_usd: float = 150000.0
    annual_property_tax_usd: float = 1800.0
    annual_insurance_premium_usd: float = 2400.0


@app.get("/", response_class=HTMLResponse)
def root_landing_page():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>GoodLife Gateway Fabric™ | Autonomous Control Plane</title>
      <style>
        body {
          margin: 0;
          font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
          background: #0A2540;
          color: #f8fafc;
          display: flex;
          align-items: center;
          justify-content: center;
          min-height: 100vh;
          padding: 24px;
        }
        .card {
          max-width: 680px;
          background: rgba(15, 23, 42, 0.88);
          border: 1px solid rgba(56, 189, 248, 0.35);
          border-radius: 16px;
          padding: 36px;
          box-shadow: 0 20px 40px rgba(0, 0, 0, 0.45);
        }
        .badge {
          display: inline-block;
          font-size: 12px;
          font-weight: 700;
          letter-spacing: 0.08em;
          text-transform: uppercase;
          color: #38bdf8;
          background: rgba(56, 189, 248, 0.12);
          border: 1px solid rgba(56, 189, 248, 0.3);
          padding: 5px 12px;
          border-radius: 999px;
        }
        h1 { margin: 16px 0 8px; font-size: 28px; }
        p { color: #cbd5e1; line-height: 1.6; font-size: 15px; }
        .actions { margin-top: 24px; display: flex; flex-wrap: wrap; gap: 12px; }
        a.btn {
          text-decoration: none;
          padding: 11px 18px;
          border-radius: 10px;
          font-weight: 600;
          font-size: 14px;
        }
        .primary { background: #38bdf8; color: #0A2540; }
        .secondary { background: rgba(255,255,255,0.08); color: #f8fafc; border: 1px solid rgba(255,255,255,0.18); }
        .footer { margin-top: 28px; font-size: 12px; color: #94a3b8; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 16px; }
      </style>
    </head>
    <body>
      <div class="card">
        <span class="badge">OSAS-1™ · Autonomous Control Plane Online (v2.0)</span>
        <h1>GoodLife Gateway Fabric™</h1>
        <p>
          Multi-Sector Spatial Risk, Live USGS/NOAA Telemetry, 5-Ring Decision & Citizen Ripple Simulator,
          and Pre-Fiduciary Asset Defense Engine by <strong>Odynex Axis Logistics LLC</strong>.
        </p>
        <div class="actions">
          <a class="btn primary" href="/docs">Interactive API Sandbox (/docs)</a>
          <a class="btn secondary" href="/api/v1/risk/profiles">Loaded Risk Profiles (JSON)</a>
          <a class="btn secondary" href="/health">System Health</a>
          <a class="btn secondary" href="https://odynexaxis.biz">Main Website & App</a>
        </div>
        <div class="footer">
          Odynex Axis Logistics LLC · NVIDIA Inception Member · Albany, Georgia · (229) 364-1658
        </div>
      </div>
    </body>
    </html>
    """


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "standard": "OSAS-1",
        "engine_version": "2.0.0",
        "layer": "autonomous-control-plane",
        "environment": os.getenv("FLY_APP_NAME", "local"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.post("/api/v1/coordinate")
def coordinate_corridor(request: CoordinationPayload):
    gate_passed, reason = verify_safety_gate(request.model_dump())
    if not gate_passed:
        logger.warning(f"VBE safety gate blocked corridor {request.corridor_id}: {reason}")
        raise HTTPException(status_code=422, detail=f"VBE Safety Gate Rejected: {reason}")

    return orchestrator.coordinate(
        corridor_id=request.corridor_id,
        asset_class=request.asset_class,
        telemetry=request.telemetry,
    )


@app.post("/api/audit-parcel")
def run_unified_parcel_audit(req: UnifiedParcelAuditRequest):
    try:
        botanical_engine = BotanicalValuationEngine()
        botanical = botanical_engine.evaluate_parcel(
            parcel_id=req.parcel_id,
            acreage=req.acreage,
            soil_ph=req.soil_ph,
            hydrology_index=req.hydrology_index,
            matched_species=SOWEGA_BOTANICAL_CATALOG[:2],
        )

        eco_calc = EcosystemCreditCalculator()
        ecosystem = eco_calc.calculate_parcel_credits(
            parcel_id=req.parcel_id,
            forested_acres=req.forested_acres,
            wetland_riparian_acres=req.wetland_riparian_acres,
            native_meadow_acres=req.native_meadow_acres,
        )

        trade_matcher = LocalToGlobalMarketMatcher()
        first_species = botanical.identified_species[0]
        harvest_kg = first_species.estimated_yield_kg_per_acre * req.acreage
        supply_chain = trade_matcher.match_local_supply(
            parcel_id=req.parcel_id,
            species_id=first_species.species_id,
            harvestable_kg=harvest_kg,
            base_wholesale_price_per_kg=first_species.wholesale_price_usd_per_kg,
        )

        unbundler = rights_mod.SplitEstateRightsUnbundler()
        transition = unbundler.generate_transition_blueprint(
            parcel_id=req.parcel_id,
            acreage=req.acreage,
            title_status=rights_mod.TitleStatus(req.title_status),
            heir_count=req.heir_count,
            botanical_net_income_usd=botanical.net_estimated_income_usd,
            corridor_adjacent=req.corridor_adjacent,
        )

        commercial = None
        if req.total_commercial_sqft > 0 or req.excess_parking_sqft > 0:
            com_opt = CommercialPropertyOptimizer()
            commercial = com_opt.analyze_commercial_parcel(
                parcel_id=req.parcel_id,
                zone_type=CommercialZoneType.RETAIL_CORRIDOR,
                total_building_sqft=req.total_commercial_sqft,
                vacant_building_sqft=req.vacant_commercial_sqft,
                excess_parking_sqft=req.excess_parking_sqft,
                rooftop_sqft=req.rooftop_sqft,
            )
global_adapter = GlobalSpatialPatternAdapter()
global_blueprints = global_adapter.match_global_patterns(
parcel_id=req.parcel_id,
local_zoning_code=req.local_zoning_code,
)
tech_matcher = TechMarketOpportunityMatcher()
tech_fit = tech_matcher.match_tech_opportunities(
parcel_id=req.parcel_id,
acreage=req.acreage,
corridor_adjacent=req.corridor_adjacent,
off_grid_energy_capable=req.off_grid_energy_capable,
)
biothermal = BioThermalSymbiosisEngine().evaluate_symbiosis(
parcel_id=req.parcel_id,
acreage=req.acreage,
hydrology_index=req.hydrology_index,
)
liquidity = SuccessionLiquidityStressTester().run_stress_test(
parcel_id=req.parcel_id,
appraised_land_value_usd=req.appraised_land_value_usd,
annual_property_tax_usd=req.annual_property_tax_usd,
annual_insurance_premium_usd=req.annual_insurance_premium_usd,
projected_annual_income_usd=botanical.net_estimated_income_usd,
)
return {
"parcel_id": req.parcel_id,
"standard": "OSAS-1",
"botanical_valuation": botanical,
"ecosystem_credits": ecosystem,
"supply_chain_match": supply_chain,
"asset_transition_blueprint": transition,
"commercial_infill": commercial,
"global_zoning_blueprints": global_blueprints,
"tech_market_fit": tech_fit,
"biothermal_symbiosis": biothermal,
"succession_liquidity": liquidity,
}
except Exception as exc:
logger.error(f"Parcel audit failed for {req.parcel_id}: {exc}")
raise HTTPException(status_code=400, detail=str(exc))
if name == "main":
import uvicorn
port = int(os.getenv("PORT", "8080"))
uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
