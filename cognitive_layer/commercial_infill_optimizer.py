from enum import Enum
from typing import List
from pydantic import BaseModel, Field

class CommercialZoneType(str, Enum):
    RETAIL_CORRIDOR = "retail_corridor"
    LIGHT_INDUSTRIAL_WAREHOUSE = "light_industrial_warehouse"
    MIXED_USE_DOWNTOWN = "mixed_use_downtown"
    OFFICE_PROFESSIONAL = "office_professional"

class CommercialRetrofitOption(BaseModel):
    retrofit_id: str
    title: str
    target_space_type: str
    estimated_annual_revenue_usd: float
    estimated_setup_cost_usd: float
    payback_period_months: int
    market_demand_driver: str
    corridor_synergy: str

class CommercialUtilizationReport(BaseModel):
    parcel_id: str
    zone_type: CommercialZoneType
    total_building_sqft: float
    vacant_building_sqft: float
    excess_parking_sqft: float
    current_dead_space_tax_drag_usd: float
    recommended_retrofits: List[CommercialRetrofitOption]
    projected_new_annual_income_usd: float

class CommercialPropertyOptimizer:
    """Identifies market-backed revenue uses for underutilized commercial buildings and pavement."""

    def analyze_commercial_parcel(
        self,
        parcel_id: str,
        zone_type: CommercialZoneType,
        total_building_sqft: float,
        vacant_building_sqft: float,
        excess_parking_sqft: float,
        rooftop_sqft: float = 0.0,
    ) -> CommercialUtilizationReport:
        
        retrofits: List[CommercialRetrofitOption] = []
        # Estimate carrying cost drag (~$2.25/sqft/yr for taxes, insurance, and upkeep on dead space)
        dead_space_drag = round((vacant_building_sqft + (excess_parking_sqft * 0.25)) * 2.25, 2)

        # 1. Excess Parking Lot Monetization (Micro-Logistics & Pop-Up Retail)
        if excess_parking_sqft >= 2500:
            rev = round((excess_parking_sqft / 1000) * 1850.0, 2)
            retrofits.append(
                CommercialRetrofitOption(
                    retrofit_id="COM-LOG-POD-01",
                    title="Corridor Micro-Logistics & Cold-Chain Locker Pad",
                    target_space_type=f"{excess_parking_sqft:,.0f} sq ft excess parking pavement",
                    estimated_annual_revenue_usd=rev,
                    estimated_setup_cost_usd=12000.0,
                    payback_period_months=max(4, int((12000.0 / max(rev, 1)) * 12)),
                    market_demand_driver="Regional LTL freight consolidation & last-mile cold storage demand",
                    corridor_synergy="Integrates directly with Project Koridor & SOWEGA Agri-Aggregation routes",
                )
            )

        # 2. Vacant Retail / Strip-Mall Space (Commissary & Botanical Processing Micro-Lab)
        if vacant_building_sqft >= 1200 and zone_type in (
            CommercialZoneType.RETAIL_CORRIDOR,
            CommercialZoneType.MIXED_USE_DOWNTOWN,
        ):
            rev = round(vacant_building_sqft * 16.50, 2)
            retrofits.append(
                CommercialRetrofitOption(
                    retrofit_id="COM-MKRS-KIT-02",
                    title="Shared Commercial Commissary & Botanical Packaging Micro-Facility",
                    target_space_type=f"{vacant_building_sqft:,.0f} sq ft vacant retail bay",
                    estimated_annual_revenue_usd=rev,
                    estimated_setup_cost_usd=28000.0,
                    payback_period_months=max(6, int((28000.0 / max(rev, 1)) * 12)),
                    market_demand_driver="Local food entrepreneurs & herbalists needing FDA/Dept of Ag certified prep space",
                    corridor_synergy="Feeds standardized goods into LocalToGlobalMarketMatcher co-packer lanes",
                )
            )

        # 3. Vacant Industrial / Warehouse Bays (Controlled-Environment Specialty Cultivation)
        if vacant_building_sqft >= 3000 and zone_type == CommercialZoneType.LIGHT_INDUSTRIAL_WAREHOUSE:
            rev = round(vacant_building_sqft * 22.00, 2)
            retrofits.append(
                CommercialRetrofitOption(
                    retrofit_id="COM-CEA-IND-03",
                    title="Indoor Vertical Specialty Crop & Gourmet Mushroom Bay",
                    target_space_type=f"{vacant_building_sqft:,.0f} sq ft idle warehouse floor",
                    estimated_annual_revenue_usd=rev,
                    estimated_setup_cost_usd=45000.0,
                    payback_period_months=max(8, int((45000.0 / max(rev, 1)) * 12)),
                    market_demand_driver="Year-round regional restaurant & specialty grocery demand for fresh culinary fungi/herbs",
                    corridor_synergy="Spent substrate cycles directly into Chitin Cycle bio-fertilizer pipeline",
                )
            )

        # 4. Flat Commercial Rooftop (Off-Grid Micro-Solar & Peak Shaving)
        if rooftop_sqft >= 4000:
            rev = round(rooftop_sqft * 1.40, 2)
            retrofits.append(
                CommercialRetrofitOption(
                    retrofit_id="COM-SOL-ROOF-04",
                    title="Commercial Rooftop Solar & Off-Grid Micro-Storage Lease",
                    target_space_type=f"{rooftop_sqft:,.0f} sq ft flat roof deck",
                    estimated_annual_revenue_usd=rev,
                    estimated_setup_cost_usd=18000.0,
                    payback_period_months=max(12, int((18000.0 / max(rev, 1)) * 12)),
                    market_demand_driver="Commercial utility peak-demand offset & federal clean-energy tax incentives",
                    corridor_synergy="Supports off-grid energy resilience standards across commercial corridors",
                )
            )

        total_new_income = round(sum(r.estimated_annual_revenue_usd for r in retrofits), 2)

        return CommercialUtilizationReport(
            parcel_id=parcel_id,
            zone_type=zone_type,
            total_building_sqft=total_building_sqft,
            vacant_building_sqft=vacant_building_sqft,
            excess_parking_sqft=excess_parking_sqft,
            current_dead_space_tax_drag_usd=dead_space_drag,
            recommended_retrofits=retrofits,
            projected_new_annual_income_usd=total_new_income,
        )
