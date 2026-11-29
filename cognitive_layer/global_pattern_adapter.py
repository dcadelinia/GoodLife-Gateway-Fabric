from enum import Enum
from typing import List
from pydantic import BaseModel, Field

class PermitSpeedTier(str, Enum):
    BY_RIGHT_FAST_TRACK = "by_right_fast_track"       # 2–4 weeks (administrative sign-off)
    CONDITIONAL_USE_MINOR = "conditional_use_minor"   # 4–8 weeks (staff/board review)
    OVERLAY_VARIANCE = "overlay_variance"             # 3–6 months (public hearing)

class GlobalSpatialBlueprint(BaseModel):
    blueprint_id: str
    origin_country: str
    model_name: str
    core_mechanism: str
    us_code_translation: str
    applicable_local_zones: List[str]
    permit_speed_tier: PermitSpeedTier
    estimated_permitting_days: int
    revenue_or_cost_impact: str
    required_compliance_checklist: List[str]

class GlobalAdaptationReport(BaseModel):
    parcel_id: str
    jurisdiction: str = "Albany-Dougherty County / State of Georgia"
    local_zoning_code: str
    matched_global_blueprints: List[GlobalSpatialBlueprint]
    average_time_saved_days: int

GLOBAL_PATTERN_LIBRARY: List[GlobalSpatialBlueprint] = [
    GlobalSpatialBlueprint(
        blueprint_id="GLB-JPN-MICRO-01",
        origin_country="Japan",
        model_name="Modular Micro-Infill & Yatai Pop-Up Retail Grid",
        core_mechanism="Non-permanent, skid-mounted micro-retail & food kiosks deployed in underutilized parking bays.",
        us_code_translation="Permitted as Mobile/Temporary Commercial Accessory Units (ANSI/NFPA 96 compliant) without permanent slab foundation permits.",
        applicable_local_zones=["C-2", "C-3", "C-5", "MU"],
        permit_speed_tier=PermitSpeedTier.BY_RIGHT_FAST_TRACK,
        estimated_permitting_days=21,
        revenue_or_cost_impact="Activates dead parking frontage in <30 days at 70% lower cap-ex than brick-and-mortar.",
        required_compliance_checklist=[
            "Verify parking ratio surplus under local Unified Development Code",
            "Submit anchored wind-load spec & utility quick-disconnect diagram",
            "Register mobile food/retail health permit if serving consumables",
        ],
    ),
    GlobalSpatialBlueprint(
        blueprint_id="GLB-NLD-CEA-02",
        origin_country="Netherlands",
        model_name="Closed-Loop Modular Controlled-Environment Botanical Pod",
        core_mechanism="Recirculating hydroponic/aeroponic climate-controlled containers for year-round medicinal herb & specialty crop production.",
        us_code_translation="Classified as Prefabricated Agricultural Equipment / Group U Utility Structure under IBC & Georgia State Minimum Codes.",
        applicable_local_zones=["AG", "C-M", "M-1", "M-2"],
        permit_speed_tier=PermitSpeedTier.BY_RIGHT_FAST_TRACK,
        estimated_permitting_days=28,
        revenue_or_cost_impact="Produces 12x annual botanical yield per sq ft using 90% less water.",
        required_compliance_checklist=[
            "UL-listed electrical & closed-loop greywater containment spec",
            "Setback verification from property line (no full building footprint review required)",
        ],
    ),
    GlobalSpatialBlueprint(
        blueprint_id="GLB-SGP-SPONGE-03",
        origin_country="Singapore",
        model_name="ABC Waters Bio-Retention & Productive Flood Corridor",
        core_mechanism="Dual-purpose stormwater bioswales planted with high-value native wetland herbs and pollinator flora.",
        us_code_translation="Qualifies under Georgia Stormwater Management Manual (GSMM) Green Infrastructure Credits & NRCS EQIP Riparian Standards.",
        applicable_local_zones=["AG", "C-2", "C-3", "M-1", "PUD"],
        permit_speed_tier=PermitSpeedTier.BY_RIGHT_FAST_TRACK,
        estimated_permitting_days=14,
        revenue_or_cost_impact="Cuts stormwater detention compliance costs while generating native botanical & mitigation credits.",
        required_compliance_checklist=[
            "Hydrological runoff calculation stamped for local engineering review",
            "Native non-invasive species planting schedule (USDA PLANTS verified)",
        ],
    ),
    GlobalSpatialBlueprint(
        blueprint_id="GLB-DEU-AGRIPV-04",
        origin_country="Germany",
        model_name="Elevated Dual-Use Agrivoltaic Canopy (Agri-PV)",
        core_mechanism="High-clearance solar racking allowing shade-tolerant herbs (Passionflower, Yaupon) and farm equipment underneath.",
        us_code_translation="Structured to preserve Georgia CUVA agricultural tax exemption while qualifying for Federal ITC clean-energy credits.",
        applicable_local_zones=["AG", "R-A"],
        permit_speed_tier=PermitSpeedTier.CONDITIONAL_USE_MINOR,
        estimated_permitting_days=45,
        revenue_or_cost_impact="Stacks solar lease/utility offset on top of active botanical crop revenue without losing ag tax status.",
        required_compliance_checklist=[
            "Maintain >65% active agricultural ground coverage for CUVA compliance",
            "Utility interconnection pre-screening & glare/setback checklist",
        ],
    ),
]

class GlobalSpatialPatternAdapter:
    """Translates international urban & agricultural models into fast-track U.S. zoning pathways."""

    def match_global_patterns(
        self,
        parcel_id: str,
        local_zoning_code: str,
        jurisdiction: str = "Albany-Dougherty County / State of Georgia",
    ) -> GlobalAdaptationReport:
        
        normalized_zone = local_zoning_code.strip().upper()
        matched = [
            bp for bp in GLOBAL_PATTERN_LIBRARY
            if normalized_zone in bp.applicable_local_zones
        ]

        # Standard custom variance/rezoning in U.S. municipalities averages ~150 days
        baseline_days = 150
        if matched:
            avg_fast_track = sum(bp.estimated_permitting_days for bp in matched) / len(matched)
            time_saved = max(0, int(baseline_days - avg_fast_track))
        else:
            time_saved = 0

        return GlobalAdaptationReport(
            parcel_id=parcel_id,
            jurisdiction=jurisdiction,
            local_zoning_code=normalized_zone,
            matched_global_blueprints=matched,
            average_time_saved_days=time_saved,
 )
