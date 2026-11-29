from pydantic import BaseModel, Field

class BioThermalSymbiosisReport(BaseModel):
    parcel_id: str
    edge_compute_kw: float
    recoverable_thermal_btu_hr: float
    heated_grow_sqft_supported: float
    annual_hvac_energy_savings_usd: float
    closed_loop_water_recycled_gal_yr: float
    combined_symbiosis_bonus_usd: float
    architecture_note: str

class BioThermalSymbiosisEngine:
    """Couples off-grid edge compute waste heat with controlled-environment botanical cultivation."""

    def calculate_symbiosis(
        self,
        parcel_id: str,
        edge_compute_kw: float,
        available_indoor_grow_sqft: float,
        botanical_gross_yield_usd: float,
    ) -> BioThermalSymbiosisReport:
        
        # 1 kW of compute generates ~3,412 BTU/hr of continuous low-grade thermal energy
        thermal_btu_hr = round(edge_compute_kw * 3412.0, 2)
        
        # ~35 BTU/hr heats 1 sq ft of insulated vertical herb/mushroom space in Georgia winters
        supported_sqft = min(available_indoor_grow_sqft, round(thermal_btu_hr / 35.0, 2))
        
        # Eliminates ~65% of cooling tower water/power on the tech side + heating fuel on the ag side
        hvac_savings = round((edge_compute_kw * 420.0) + (supported_sqft * 3.10), 2)
        water_recycled = round(edge_compute_kw * 1850.0, 2)
        
        # Symbiosis increases botanical crop cycles from seasonal to year-round (+28% yield lift)
        yield_lift_bonus = round(botanical_gross_yield_usd * 0.28, 2)
        total_bonus = round(hvac_savings + yield_lift_bonus, 2)

        return BioThermalSymbiosisReport(
            parcel_id=parcel_id,
            edge_compute_kw=edge_compute_kw,
            recoverable_thermal_btu_hr=thermal_btu_hr,
            heated_grow_sqft_supported=supported_sqft,
            annual_hvac_energy_savings_usd=hvac_savings,
            closed_loop_water_recycled_gal_yr=water_recycled,
            combined_symbiosis_bonus_usd=total_bonus,
            architecture_note=(
                "Closed-Loop Symbiosis Active: Edge AI compute heat warms botanical/fungal bays "
                "while plant transpiration & bio-filtration cool closed-loop liquid lines with zero municipal water draw."
            ),
     )
