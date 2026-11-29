from enum import Enum
from typing import List, Dict
from pydantic import BaseModel, Field

class TitleStatus(str, Enum):
    CLEAR_FEE_SIMPLE = "clear_fee_simple"
    HEIRS_PROPERTY_FRACTIONAL = "heirs_property_fractional"
    TRUST_OR_LLC_HELD = "trust_or_llc_held"
    TAX_LIEN_AT_RISK = "tax_lien_at_risk"

class UnbundledRightType(str, Enum):
    AGRO_BOTANICAL_SURFACE = "agro_botanical_surface"
    ECOSYSTEM_CARBON_CREDIT = "ecosystem_carbon_credit"
    INFRASTRUCTURE_CORRIDOR_ROW = "infrastructure_corridor_row"
    CONSERVATION_EASEMENT = "conservation_easement"

class UnbundledAssetPackage(BaseModel):
    right_type: UnbundledRightType
    annual_recurring_yield_usd: float = Field(..., ge=0)
    upfront_tax_credit_or_grant_usd: float = Field(default=0.0, ge=0)
    term_years: int = Field(..., ge=1)
    preserves_family_deed: bool = True
    assigned_advisor_node: str

class AssetTransitionBlueprint(BaseModel):
    parcel_id: str
    state_code: str = "GA"
    acreage: float
    title_status: TitleStatus
    uphpa_protection_eligible: bool
    fractional_heir_count: int = Field(default=1, ge=1)
    unbundled_packages: List[UnbundledAssetPackage]
    total_projected_liquidity_usd: float
    recommended_entity_structure: str
    blocking_issues: List[str] = Field(default_factory=list)

class SplitEstateRightsUnbundler:
    """Separates land equity into leasable, non-destructive cash-flow layers."""

    def generate_transition_blueprint(
        self,
        parcel_id: str,
        acreage: float,
        title_status: TitleStatus,
        heir_count: int,
        botanical_net_income_usd: float,
        corridor_adjacent: bool = False,
        wetland_or_forest_ratio: float = 0.5,
    ) -> AssetTransitionBlueprint:
        
        blocking_issues: List[str] = []
        uphpa_eligible = title_status == TitleStatus.HEIRS_PROPERTY_FRACTIONAL and heir_count > 1

        if uphpa_eligible:
            blocking_issues.append(
                "Fractional Heirs' Property detected: Consolidate title via Georgia UPHPA / Family LLC before executing commercial leases."
            )
        if title_status == TitleStatus.TAX_LIEN_AT_RISK:
            blocking_issues.append(
                "Immediate tax lien risk: Prioritize ecosystem credit advance or emergency grant routing."
            )

        packages: List[UnbundledAssetPackage] = []

        # 1. Surface Agro-Botanical Lease
        if botanical_net_income_usd > 0:
            packages.append(
                UnbundledAssetPackage(
                    right_type=UnbundledRightType.AGRO_BOTANICAL_SURFACE,
                    annual_recurring_yield_usd=round(botanical_net_income_usd, 2),
                    term_years=5,
                    assigned_advisor_node="Land Professional & Attorney",
                )
            )

        # 2. Ecosystem & Carbon Credit Ledger
        ecosystem_yield = round(acreage * wetland_or_forest_ratio * 145.0, 2)
        if ecosystem_yield > 0:
            packages.append(
                UnbundledAssetPackage(
                    right_type=UnbundledRightType.ECOSYSTEM_CARBON_CREDIT,
                    annual_recurring_yield_usd=ecosystem_yield,
                    term_years=15,
                    assigned_advisor_node="Land Professional & Fiduciary",
                )
            )

        # 3. Project Koridor Infrastructure Right-of-Way
        if corridor_adjacent:
            packages.append(
                UnbundledAssetPackage(
                    right_type=UnbundledRightType.INFRASTRUCTURE_CORRIDOR_ROW,
                    annual_recurring_yield_usd=round(acreage * 320.0, 2),
                    term_years=25,
                    assigned_advisor_node="Attorney & Financial Advisor",
                )
            )

        # 4. Conservation Easement Tax Deduction Model
        if acreage >= 15.0 and wetland_or_forest_ratio >= 0.4:
            packages.append(
                UnbundledAssetPackage(
                    right_type=UnbundledRightType.CONSERVATION_EASEMENT,
                    annual_recurring_yield_usd=0.0,
                    upfront_tax_credit_or_grant_usd=round(acreage * 1850.0, 2),
                    term_years=30,
                    assigned_advisor_node="CPA & Attorney",
                )
            )

        total_liquidity = sum(
            (p.annual_recurring_yield_usd * min(p.term_years, 5)) + p.upfront_tax_credit_or_grant_usd
            for p in packages
        )

        entity_rec = (
            "Georgia Series LLC + Irrevocable Family Land Trust"
            if heir_count > 1 or acreage >= 25
            else "Single-Member Holding LLC with Transfer-on-Death Deed"
        )

        return AssetTransitionBlueprint(
            parcel_id=parcel_id,
            acreage=acreage,
            title_status=title_status,
            uphpa_protection_eligible=uphpa_eligible,
            fractional_heir_count=heir_count,
            unbundled_packages=packages,
            total_projected_liquidity_usd=round(total_liquidity, 2),
            recommended_entity_structure=entity_rec,
            blocking_issues=blocking_issues,
        )
