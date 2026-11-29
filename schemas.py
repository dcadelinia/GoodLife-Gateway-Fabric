"""Request / response schemas."""

from __future__ import annotations

from typing import Any, Dict, Optional

from pydantic import BaseModel, EmailStr, Field


class TelemetryPayload(BaseModel):
    route_uuid: str
    node_id: str = "UNKNOWN"
    hardware_fault_condition: bool = False
    efficiency_pct: Optional[float] = None
    metrics: Dict[str, Any] = Field(default_factory=dict)


class ContactForm(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    email: EmailStr
    message: str = Field(..., min_length=1, max_length=5000)
    organization: Optional[str] = None


class VBEProposalRequest(BaseModel):
    action_type: str
    payload: Dict[str, Any]
    reason: str = ""
    requested_by: str = "operator"


class VBEDecisionRequest(BaseModel):
    approved: bool
    decided_by: str
    note: str = ""


class HealthResponse(BaseModel):
    status: str
    matrix_loop: str
    version: str = "1.2.0"
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field

class HarvestType(str, Enum):
    WILD_CRAFTED = "wild_crafted"
    AGROFORESTRY = "agroforestry"
    REGENERATIVE_CROP = "regenerative_crop"
    BIO_REFINERY_FEEDSTOCK = "bio_refinery_feedstock"

class MarketChannel(str, Enum):
    NUTRACEUTICAL = "nutraceutical"
    COSMETIC_EXTRACT = "cosmetic_extract"
    CULINARY_SPECIALTY = "culinary_specialty"
    BIO_POLYMER_RESIN = "bio_polymer_resin"

class BotanicalSpeciesProfile(BaseModel):
    species_id: str = Field(..., description="USDA PLANTS symbol or internal taxonomy ID")
    common_name: str
    scientific_name: str
    target_compounds: List[str] = Field(default_factory=list, description="e.g., Tannins, Caffeine, Flavonoids")
    market_channels: List[MarketChannel]
    harvest_type: HarvestType
    estimated_yield_kg_per_acre: float = Field(..., gt=0)
    wholesale_price_usd_per_kg: float = Field(..., gt=0)
    sustainability_rotation_months: int = Field(default=12, ge=1)
    protected_status_check: bool = Field(default=True, description="True if compliant with state/federal harvesting rules")

class BotanicalValuationNode(BaseModel):
    parcel_id: str
    region_code: str = Field(default="SOWEGA-GA")
    acreage: float = Field(..., gt=0)
    soil_ph: float = Field(..., ge=3.0, le=10.0)
    hydrology_index: float = Field(..., ge=0.0, le=1.0, description="0.0 = arid, 1.0 = wetland/riparian")
    identified_species: List[BotanicalSpeciesProfile]
    gross_annual_value_usd: float = 0.0
    net_estimated_income_usd: float = 0.0
    eligible_grant_programs: List[str] = Field(default_factory=list)
    chitin_cycle_compatible: bool = Field(default=True, description="Whether post-extraction biomass feeds bio-refinery")
