from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field

class FulfillmentPathway(str, Enum):
    BULK_INGREDIENT_EXPORT = "bulk_ingredient_export"
    CO_MANUFACTURED_FINISHED_GOOD = "co_manufactured_finished_good"
    REGIONAL_BIO_REFINERY_TOLLING = "regional_bio_refinery_tolling"

class ExternalMarketMatch(BaseModel):
    match_id: str
    target_market_region: str
    buyer_or_copacker_type: str
    pathway: FulfillmentPathway
    required_ingredient_sku: str
    minimum_order_kg: float
    estimated_value_multiplier: float = Field(..., description="e.g., 1.0x for raw bulk, 3.4x for finished bottled/packaged good")
    logistics_hub_route: str
    compliance_requirements: List[str]

class SupplyChainTradeReport(BaseModel):
    parcel_id: str
    source_region: str = "SOWEGA-GA"
    available_feedstock_kg: float
    raw_bulk_value_usd: float
    upgraded_product_potential_usd: float
    recommended_matches: List[ExternalMarketMatch]
    consolidation_note: str

# Seed trade routes linking Southwest Georgia inputs to external production & buyer markets
ACTIVE_TRADE_CORRIDORS: List[ExternalMarketMatch] = [
    ExternalMarketMatch(
        match_id="MKT-ATL-BEV-01",
        target_market_region="Atlanta Metro & Southeast Beverage Co-Packers",
        buyer_or_copacker_type="Functional Beverage & RTD Tea Co-Manufacturer",
        pathway=FulfillmentPathway.CO_MANUFACTURED_FINISHED_GOOD,
        required_ingredient_sku="ILVO-DRY-LEAF (Dried Yaupon Holly)",
        minimum_order_kg=250.0,
        estimated_value_multiplier=3.2,
        logistics_hub_route="Albany US-19 North -> I-75 Atlanta Consolidation Hub",
        compliance_requirements=["FDA Food Facility Registration", "COA Moisture < 8%"],
    ),
    ExternalMarketMatch(
        match_id="MKT-SAV-EXP-02",
        target_market_region="Port of Savannah -> European & Asian Nutraceutical Buyers",
        buyer_or_copacker_type="Botanical Extract & Bulk Ingredient Distributor",
        pathway=FulfillmentPathway.BULK_INGREDIENT_EXPORT,
        required_ingredient_sku="SERE2-BERRY-STD (Saw Palmetto Standardized Berry)",
        minimum_order_kg=500.0,
        estimated_value_multiplier=1.45,
        logistics_hub_route="SOWEGA Agri-Aggregation -> Port of Savannah Export Lane",
        compliance_requirements=["Phytosanitary Certificate", "Heavy Metal & Pesticide Screening"],
    ),
    ExternalMarketMatch(
        match_id="MKT-JAX-COS-03",
        target_market_region="Jacksonville & Florida Clean-Beauty Formulators",
        buyer_or_copacker_type="Private-Label Skincare & Natural Repellent Lab",
        pathway=FulfillmentPathway.CO_MANUFACTURED_FINISHED_GOOD,
        required_ingredient_sku="CAAM2-OIL-EXT (Beautyberry Callicarpenal Extract)",
        minimum_order_kg=100.0,
        estimated_value_multiplier=4.1,
        logistics_hub_route="Albany -> US-82 / I-75 South Cold-Chain LTL",
        compliance_requirements=["GMP Cosmetic Batch Sheet", "GC-MS Purity Profile"],
    ),
]

class LocalToGlobalMarketMatcher:
    """Matches SOWEGA botanical/agricultural yields to external co-manufacturers and buyer markets."""

    def match_local_supply(
        self,
        parcel_id: str,
        species_id: str,
        harvestable_kg: float,
        base_wholesale_price_per_kg: float,
    ) -> SupplyChainTradeReport:
        
        raw_value = round(harvestable_kg * base_wholesale_price_per_kg, 2)
        matches = [
            m for m in ACTIVE_TRADE_CORRIDORS
            if m.required_ingredient_sku.startswith(species_id)
        ]

        best_multiplier = max((m.estimated_value_multiplier for m in matches), default=1.0)
        upgraded_value = round(raw_value * best_multiplier, 2)

        under_moq = any(harvestable_kg < m.minimum_order_kg for m in matches)
        consolidation_msg = (
            "Co-op Pallet Aggregation Recommended: Pool harvest with neighboring SOWEGA parcels via Odynex Axis Logistics to meet buyer MOQ and cut LTL freight rates."
            if under_moq or harvestable_kg < 500.0
            else "Direct Full-Pallet Dispatch Ready: Harvest volume meets direct commercial buyer threshold."
        )

        return SupplyChainTradeReport(
            parcel_id=parcel_id,
            available_feedstock_kg=harvestable_kg,
            raw_bulk_value_usd=raw_value,
            upgraded_product_potential_usd=upgraded_value,
            recommended_matches=matches,
            consolidation_note=consolidation_msg,
)
