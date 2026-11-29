from typing import List
from pydantic import BaseModel, Field

class EcologicalCreditStream(BaseModel):
    credit_category: str
    eligible_acres: float
    annual_units_generated: float
    unit_label: str
    spot_price_usd: float
    annual_revenue_usd: float
    registry_standard: str

class EcosystemCreditLedger(BaseModel):
    parcel_id: str
    total_annual_ecosystem_revenue_usd: float
    ten_year_contract_value_usd: float
    credit_streams: List[EcologicalCreditStream]
    stackable_with_botanical_harvest: bool = True

class EcosystemCreditCalculator:
    """Calculates passive carbon, wetland, and biodiversity credit yields from EarthTwin layers."""

    def __init__(
        self,
        carbon_price_per_ton: float = 28.00,
        wetland_credit_per_acre: float = 310.00,
        pollinator_credit_per_acre: float = 115.00,
    ):
        self.carbon_price_per_ton = carbon_price_per_ton
        self.wetland_credit_per_acre = wetland_credit_per_acre
        self.pollinator_credit_per_acre = pollinator_credit_per_acre

    def calculate_parcel_credits(
        self,
        parcel_id: str,
        forested_acres: float,
        wetland_riparian_acres: float,
        native_meadow_acres: float,
    ) -> EcosystemCreditLedger:
        
        streams: List[EcologicalCreditStream] = []

        # 1. Improved Forest Management (IFM) Carbon Sequestration (~2.8 metric tons/acre/yr in GA Coastal Plain)
        if forested_acres > 0:
            tons = round(forested_acres * 2.8, 2)
            rev = round(tons * self.carbon_price_per_ton, 2)
            streams.append(
                EcologicalCreditStream(
                    credit_category="Forest Carbon Sequestration",
                    eligible_acres=forested_acres,
                    annual_units_generated=tons,
                    unit_label="Metric Tons CO2e",
                    spot_price_usd=self.carbon_price_per_ton,
                    annual_revenue_usd=rev,
                    registry_standard="ACR / Verra Improved Forest Management",
                )
            )

        # 2. Riparian & Wetland Mitigation Banking Credits (Flint River / Watershed Buffers)
        if wetland_riparian_acres > 0:
            rev = round(wetland_riparian_acres * self.wetland_credit_per_acre, 2)
            streams.append(
                EcologicalCreditStream(
                    credit_category="Watershed & Wetland Mitigation",
                    eligible_acres=wetland_riparian_acres,
                    annual_units_generated=wetland_riparian_acres,
                    unit_label="Riparian Buffer Acres",
                    spot_price_usd=self.wetland_credit_per_acre,
                    annual_revenue_usd=rev,
                    registry_standard="USACE / Georgia EPD Mitigation Banking",
                )
            )

        # 3. Native Pollinator & Biodiversity Habitat Credits
        if native_meadow_acres > 0:
            rev = round(native_meadow_acres * self.pollinator_credit_per_acre, 2)
            streams.append(
                EcologicalCreditStream(
                    credit_category="Biodiversity & Pollinator Corridor",
                    eligible_acres=native_meadow_acres,
                    annual_units_generated=native_meadow_acres,
                    unit_label="Habitat Acres",
                    spot_price_usd=self.pollinator_credit_per_acre,
                    annual_revenue_usd=rev,
                    registry_standard="NRCS Conservation Stewardship / Voluntary Biodiversity",
                )
            )

        total_annual = round(sum(s.annual_revenue_usd for s in streams), 2)

        return EcosystemCreditLedger(
            parcel_id=parcel_id,
            total_annual_ecosystem_revenue_usd=total_annual,
            ten_year_contract_value_usd=round(total_annual * 10, 2),
            credit_streams=streams,
            stackable_with_botanical_harvest=True,
        )
