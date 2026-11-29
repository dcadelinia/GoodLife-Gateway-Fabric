from enum import Enum
from typing import List
from pydantic import BaseModel, Field

class InstitutionalSector(str, Enum):
    MUNICIPALITY = "municipality"
    LOGISTICS_FREIGHT = "logistics_freight"
    MILITARY_DEFENSE = "military_defense"
    HEALTHCARE = "healthcare"
    SPORTS_CIVIC_VENUE = "sports_civic_venue"
    AQUATIC_WILDLIFE = "aquatic_wildlife"

class SectorGlobalBlueprint(BaseModel):
    blueprint_id: str
    sector: InstitutionalSector
    origin_country: str
    international_model: str
    operational_benefit: str
    us_regulatory_alignment: List[str]
    eligible_federal_state_grants: List[str]
    deployment_timeline_weeks: int
    local_corridor_tie_in: str

SECTOR_BLUEPRINT_REGISTRY: List[SectorGlobalBlueprint] = [
    SectorGlobalBlueprint(
        blueprint_id="SEC-MUN-NLD-01",
        sector=InstitutionalSector.MUNICIPALITY,
        origin_country="Netherlands",
        international_model="Room for the River & Sponge-City Bioswale Network",
        operational_benefit="Absorbs flash-flood runoff in low-lying urban basins while lowering municipal maintenance costs.",
        us_regulatory_alignment=[
            "Georgia Stormwater Management Manual (GSMM)",
            "EPA Clean Water Act Section 319 Nonpoint Source Guidelines",
        ],
        eligible_federal_state_grants=[
            "FEMA Building Resilient Infrastructure and Communities (BRIC)",
            "GEFA Clean Water State Revolving Fund",
        ],
        deployment_timeline_weeks=8,
        local_corridor_tie_in="Flint River Basin & North Slappey Blvd Stormwater Infill",
    ),
    SectorGlobalBlueprint(
        blueprint_id="SEC-LOG-DEU-02",
        sector=InstitutionalSector.LOGISTICS_FREIGHT,
        origin_country="Germany",
        international_model="Automated Micro-Consolidation & Cold-Chain Relay Hubs",
        operational_benefit="Aggregates regional LTL agricultural and commercial freight onto off-peak corridor routes.",
        us_regulatory_alignment=[
            "FMCSA Commercial Freight & Cold-Chain Standards",
            "Municipal C-M / M-1 By-Right Accessory Logistics Overlay",
        ],
        eligible_federal_state_grants=[
            "USDOT Strengthening Mobility and Revolutionizing Transportation (SMART)",
            "USDA Regional Food Business Center Infrastructure Grants",
        ],
        deployment_timeline_weeks=6,
        local_corridor_tie_in="Odynex Axis Logistics & Project Koridor Intermodal Spine",
    ),
    SectorGlobalBlueprint(
        blueprint_id="SEC-MIL-ISR-03",
        sector=InstitutionalSector.MILITARY_DEFENSE,
        origin_country="Israel",
        international_model="Islandable Tactical Micro-Grid & Closed-Loop Water/Bio-Resilience",
        operational_benefit="Ensures 100% off-grid power and water continuity for defense logistics installations during grid failures.",
        us_regulatory_alignment=[
            "DoD Unified Facilities Criteria (UFC 3-540-01 & UFC 1-200-02)",
            "NDAA Section 318 Installation Energy Resilience Mandate",
        ],
        eligible_federal_state_grants=[
            "DoD OLDCC Defense Community Infrastructure Program (DCIP)",
            "DOE Federal Energy Management Program (FEMP) AFFECT Grants",
        ],
        deployment_timeline_weeks=12,
        local_corridor_tie_in="Marine Corps Logistics Base (MCLB) Albany Perimeter Resilience",
    ),
    SectorGlobalBlueprint(
        blueprint_id="SEC-HLT-SGP-04",
        sector=InstitutionalSector.HEALTHCARE,
        origin_country="Singapore",
        international_model="Biophilic Healing Campuses & Rural Cold-Chain Micro-Depot Network",
        operational_benefit="Lowers hospital cooling loads via therapeutic native botanical gardens and extends rural pharmacy delivery.",
        us_regulatory_alignment=[
            "FGI Guidelines for Design and Construction of Hospitals",
            "FDA DSCSA Cold-Chain Integrity & FAA Part 107 Rural Delivery Rules",
        ],
        eligible_federal_state_grants=[
            "HRSA Rural Health Care Services Outreach & Network Grants",
            "USDA Distance Learning and Telemedicine / Community Facilities Grants",
        ],
        deployment_timeline_weeks=10,
        local_corridor_tie_in="Phoebe Putney / SOWEGA Regional Rural Clinic Connectivity",
    ),
    SectorGlobalBlueprint(
        blueprint_id="SEC-SPT-AUS-05",
        sector=InstitutionalSector.SPORTS_CIVIC_VENUE,
        origin_country="Australia",
        international_model="Solar-Canopy Multi-Sport Hubs & Civic Resilience Shelters",
        operational_benefit="Generates off-grid stadium power, hosts youth STEM/fitness festivals, and doubles as a hardened disaster shelter.",
        us_regulatory_alignment=[
            "ICC 500 Storm Shelter Standard & NFPA 101 Life Safety Code",
            "IRS Section 6417 Direct Pay Clean Energy Tax Credit for Municipalities",
        ],
        eligible_federal_state_grants=[
            "FEMA Hazard Mitigation Grant Program (HMGP - Community Safe Rooms)",
            "National Park Service Land and Water Conservation Fund (LWCF)",
        ],
        deployment_timeline_weeks=10,
        local_corridor_tie_in="RiverFront Park & SOWEGA Community Sports/Festival Infrastructure",
    ),
    SectorGlobalBlueprint(
        blueprint_id="SEC-AQU-NZL-06",
        sector=InstitutionalSector.AQUATIC_WILDLIFE,
        origin_country="New Zealand",
        international_model="Real-Time Bio-Acoustic Watershed Telemetry & Riparian Credit Corridors",
        operational_benefit="Tracks fish passage, water quality, and native wildlife while paying riparian landowners for habitat protection.",
        us_regulatory_alignment=[
            "USACE Section 404 Stream & Wetland Mitigation Banking Rules",
            "Georgia EPD Trout/Warm-Water Stream Buffer Standards",
        ],
        eligible_federal_state_grants=[
            "USFWS Partners for Fish and Wildlife & National Fish Passage Program",
            "NRCS Regional Conservation Partnership Program (RCPP)",
        ],
        deployment_timeline_weeks=5,
        local_corridor_tie_in="Flint River Aquatic Corridor & EarthTwin Hydrological Sensors",
    ),
]

class MultiSectorGlobalAdapter:
    """Matches municipalities and institutional sectors to code-compliant international blueprints."""

    def get_sector_blueprints(
        self,
        sector: InstitutionalSector,
    ) -> List[SectorGlobalBlueprint]:
        return [bp for bp in SECTOR_BLUEPRINT_REGISTRY if bp.sector == sector]

    def get_all_sectors_summary(self) -> dict:
        return {
            sector.value: [bp.model_dump() for bp in self.get_sector_blueprints(sector)]
            for sector in InstitutionalSector
        }
      
