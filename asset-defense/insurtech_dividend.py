from pydantic import BaseModel, Field

class InsurTechDividendReport(BaseModel):
    parcel_id: str
    current_annual_premium_usd: float
    mitigation_risk_score: int = Field(..., ge=0, le=100)
    estimated_premium_discount_pct: float
    annual_insurance_savings_usd: float
    underwriting_readiness_tags: list[str]

class InsurTechDividendCalculator:
    """Translates EarthTwin flood, fire-buffer, and off-grid resilience into actuarial savings."""

    def calculate_dividend(
        self,
        parcel_id: str,
        current_annual_premium_usd: float,
        has_sponge_stormwater_buffer: bool = True,
        has_defensible_botanical_firebreak: bool = True,
        has_off_grid_backup_power: bool = True,
        has_lidar_earthtwin_baseline: bool = True,
    ) -> InsurTechDividendReport:
        
        score = 30
        tags: list[str] = []

        if has_lidar_earthtwin_baseline:
            score += 20
            tags.append("OSAS-1 Verified LiDAR & Elevation Baseline")
        if has_sponge_stormwater_buffer:
            score += 20
            tags.append("GSMM Bio-Retention Flood Mitigation Active")
        if has_defensible_botanical_firebreak:
            score += 15
            tags.append("Managed Native Agro-Buffer / Reduced Brush Fuel Load")
        if has_off_grid_backup_power:
            score += 15
            tags.append("Islandable Micro-Grid / Zero Cold-Chain Spoilage Exposure")

        # Up to 22% estimated commercial/farm policy reduction for verified multi-hazard mitigation
        discount_pct = round(min(22.0, (score / 100.0) * 22.0), 1)
        savings = round(current_annual_premium_usd * (discount_pct / 100.0), 2)

        return InsurTechDividendReport(
            parcel_id=parcel_id,
            current_annual_premium_usd=current_annual_premium_usd,
            mitigation_risk_score=score,
            estimated_premium_discount_pct=discount_pct,
            annual_insurance_savings_usd=savings,
            underwriting_readiness_tags=tags,
   )
