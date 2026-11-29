from enum import Enum
from typing import List
from pydantic import BaseModel, Field

class TechMarketVertical(str, Enum):
    MODULAR_EDGE_COMPUTE = "modular_edge_compute"
    PHYSICAL_AI_ROBOTICS_TESTBED = "physical_ai_robotics_testbed"
    SYNTHETIC_TWIN_DATA_LICENSING = "synthetic_twin_data_licensing"
    INDUSTRIAL_IOT_TELEMETRY = "industrial_iot_telemetry"

class TechTenantOpportunity(BaseModel):
    opportunity_id: str
    vertical: TechMarketVertical
    target_tech_buyer: str
    site_requirement: str
    estimated_annual_lease_or_license_usd: float
    grid_impact: str
    regulatory_advantage: str

class TechInfrastructureReport(BaseModel):
    parcel_id: str
    tech_readiness_score: int = Field(..., ge=0, le=100)
    matched_opportunities: List[TechTenantOpportunity]
    total_projected_tech_revenue_usd: float

class TechMarketOpportunityMatcher:
    """Matches parcels and digital twins to high-growth AI, robotics, and edge-compute markets."""

    def evaluate_tech_market_fit(
        self,
        parcel_id: str,
        acreage: float,
        vacant_commercial_sqft: float,
        fiber_or_corridor_adjacent: bool,
        off_grid_energy_capable: bool,
        has_lidar_earthtwin: bool = True,
    ) -> TechInfrastructureReport:
        
        opportunities: List[TechTenantOpportunity] =
        score = 40 if has_lidar_earthtwin else 15

        # 1. Off-Grid Modular Edge Compute Pods
        if off_grid_energy_capable and (acreage >= 2.0 or vacant_commercial_sqft >= 2000):
            score += 25
            rev = round(max(acreage * 2400.0, vacant_commercial_sqft * 18.0), 2)
            opportunities.append(
                TechTenantOpportunity(
                    opportunity_id="TECH-EDGE-01",
                    vertical=TechMarketVertical.MODULAR_EDGE_COMPUTE,
                    target_tech_buyer="Edge AI Cloud Providers & Regional Enterprise Inference Operators",
                    site_requirement="Closed-loop cooling + independent solar/bio-battery micro-grid pad",
                    estimated_annual_lease_or_license_usd=rev,
                    grid_impact="Zero public grid draw; 100% off-grid closed-loop operation",
                    regulatory_advantage="Bypasses utility interconnection queues via behind-the-meter power",
                )
            )

        # 2. Physical AI, Ag-Robotics & Drone Proving Grounds
        if acreage >= 10.0:
            score += 20
            rev = round(acreage * 450.0, 2)
            opportunities.append(
                TechTenantOpportunity(
                    opportunity_id="TECH-PHYS-02",
                    vertical=TechMarketVertical.PHYSICAL_AI_ROBOTICS_TESTBED,
                    target_tech_buyer="Autonomous Ag-Robotics, Delivery Drone & Defense Logistics Startups",
                    site_requirement="Multi-terrain acreage with active 3D LiDAR spatial baseline",
                    estimated_annual_lease_or_license_usd=rev,
                    grid_impact="Minimal; mobile field charging stations",
                    regulatory_advantage="Pre-mapped under OSAS-1 for rapid FAA Part 107 / field testing compliance",
                )
            )

        # 3. Synthetic 3D World-Model & Digital Twin Data Licensing
        if has_lidar_earthtwin:
            score += 15
            rev = round(max(3500.0, acreage * 120.0), 2)
            opportunities.append(
                TechTenantOpportunity(
                    opportunity_id="TECH-TWIN-03",
                    vertical=TechMarketVertical.SYNTHETIC_TWIN_DATA_LICENSING,
                    target_tech_buyer="Spatial AI World-Model Labs, InsurTech & Precision Forestry Platforms",
                    site_requirement="OSAS-1 verified LiDAR, hydrology, and botanical telemetry feed",
                    estimated_annual_lease_or_license_usd=rev,
                    grid_impact="Zero physical footprint (pure data licensing)",
                    regulatory_advantage="Monetizes anonymized spatial telemetry while preserving landowner privacy",
                )
            )

        total_rev = round(sum(o.estimated_annual_lease_or_license_usd for o in opportunities), 2)

        return TechInfrastructureReport(
            parcel_id=parcel_id,
            tech_readiness_score=min(100, score),
            matched_opportunities=opportunities,
            total_projected_tech_revenue_usd=total_rev,
)
