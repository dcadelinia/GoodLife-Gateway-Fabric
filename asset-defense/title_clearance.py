from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field

class DeedRiskLevel(str, Enum):
    LOW = "low"
    MODERATE = "moderate"
    CRITICAL_PARTITION_RISK = "critical_partition_risk"

class HeirStakeholder(BaseModel):
    heir_id: str
    ownership_fraction: float = Field(..., gt=0.0, le=1.0)
    in_state_resident: bool = True
    consent_status: str = Field(default="pending", description="signed, pending, or disputed")

class TitleClearanceReport(BaseModel):
    parcel_id: str
    state_code: str = "GA"
    verified_ownership_sum: float
    unaccounted_fraction: float
    risk_level: DeedRiskLevel
    uphpa_protections_active: bool
    delinquent_tax_balance_usd: float
    required_legal_actions: List[str]
    attorney_packet_ready: bool

class HeirsPropertyTitleEngine:
    """Audits fractional title clouds and prepares Georgia UPHPA consolidation packets."""

    def audit_title_chain(
        self,
        parcel_id: str,
        heirs: List[HeirStakeholder],
        delinquent_tax_balance_usd: float = 0.0,
        has_recorded_plat_survey: bool = True,
    ) -> TitleClearanceReport:
        
        verified_sum = round(sum(h.ownership_fraction for h in heirs), 4)
        unaccounted = round(max(0.0, 1.0 - verified_sum), 4)
        actions: List[str] = []

        if not has_recorded_plat_survey:
            actions.append("Commission boundary & LiDAR plat survey via Land Professional node.")

        if unaccounted > 0.01:
            actions.append(
                f"Locate missing heirs accounting for {unaccounted * 100:.1f}% unverified title interest."
            )

        disputed_heirs = [h for h in heirs if h.consent_status == "disputed"]
        out_of_state_count = sum(1 for h in heirs if not h.in_state_resident)

        if delinquent_tax_balance_usd > 0:
            actions.append(
                f"Clear ${delinquent_tax_balance_usd:,.2f} county tax lien immediately via emergency grant/credit advance."
            )

        if len(heirs) > 1:
            actions.append(
                "Invoke Georgia Uniform Partition of Heirs Property Act (UPHPA) appraisal & buyout protections."
            )
            actions.append(
                "Draft Family LLC Operating Agreement / Land Trust consolidation deed for Attorney review."
            )

        if delinquent_tax_balance_usd > 0 or len(disputed_heirs) > 0 or unaccounted > 0.15:
            risk = DeedRiskLevel.CRITICAL_PARTITION_RISK
        elif len(heirs) > 1 or out_of_state_count > 0:
            risk = DeedRiskLevel.MODERATE
        else:
            risk = DeedRiskLevel.LOW

        packet_ready = has_recorded_plat_survey and delinquent_tax_balance_usd == 0 and unaccounted <= 0.05

        return TitleClearanceReport(
            parcel_id=parcel_id,
            verified_ownership_sum=verified_sum,
            unaccounted_fraction=unaccounted,
            risk_level=risk,
            uphpa_protections_active=len(heirs) > 1,
            delinquent_tax_balance_usd=delinquent_tax_balance_usd,
            required_legal_actions=actions,
            attorney_packet_ready=packet_ready,
        )
