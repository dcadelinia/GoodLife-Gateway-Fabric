import pytest
from asset_defense.rights_unbundler import (
    SplitEstateRightsUnbundler,
    TitleStatus,
    UnbundledRightType,
)
from vbe_gate import (
    validate_asset_transition_offer,
    AssetDefenseGateError,
)


@pytest.fixture
def unbundler():
    return SplitEstateRightsUnbundler()


def test_split_estate_unbundler_clear_title_corridor_parcel(unbundler):
    """Verify liquidity calculation and package generation for a clear-title corridor parcel."""
    blueprint = unbundler.generate_transition_blueprint(
        parcel_id="GA-DOUGHERTY-001",
        acreage=40.0,
        title_status=TitleStatus.CLEAR_FEE_SIMPLE,
        heir_count=1,
        botanical_net_income_usd=12500.00,
        corridor_adjacent=True,
        wetland_or_forest_ratio=0.5,
    )

    assert blueprint.parcel_id == "GA-DOUGHERTY-001"
    assert blueprint.uphpa_protection_eligible is False
    assert len(blueprint.blocking_issues) == 0
    assert blueprint.recommended_entity_structure == "Georgia Series LLC + Irrevocable Family Land Trust"

    package_types = {pkg.right_type for pkg in blueprint.unbundled_packages}
    assert package_types == {
        UnbundledRightType.AGRO_BOTANICAL_SURFACE,
        UnbundledRightType.ECOSYSTEM_CARBON_CREDIT,
        UnbundledRightType.INFRASTRUCTURE_CORRIDOR_ROW,
        UnbundledRightType.CONSERVATION_EASEMENT,
    }

    # Expected 5-year liquidity:
    # Botanical: 12,500 * 5 = 62,500
    # Ecosystem: (40 * 0.5 * 145) * 5 = 14,500
    # Corridor: (40 * 320) * 5 = 64,000
    # Conservation Upfront: 40 * 1850 = 74,000
    # Total = 215,000.00
    assert blueprint.total_projected_liquidity_usd == 215000.00


def test_split_estate_unbundler_heirs_property_flags_uphpa(unbundler):
    """Ensure fractional heirs' property triggers Georgia UPHPA protection and blocking alert."""
    blueprint = unbundler.generate_transition_blueprint(
        parcel_id="GA-DOUGHERTY-002",
        acreage=12.0,
        title_status=TitleStatus.HEIRS_PROPERTY_FRACTIONAL,
        heir_count=5,
        botanical_net_income_usd=4200.00,
        corridor_adjacent=False,
        wetland_or_forest_ratio=0.3,
    )

    assert blueprint.uphpa_protection_eligible is True
    assert len(blueprint.blocking_issues) == 1
    assert "UPHPA" in blueprint.blocking_issues[0]
    # Acreage < 15 and forest ratio < 0.4 should exclude conservation easement
    package_types = {pkg.right_type for pkg in blueprint.unbundled_packages}
    assert UnbundledRightType.CONSERVATION_EASEMENT not in package_types


def test_split_estate_unbundler_tax_lien_alert(unbundler):
    """Verify tax-lien status raises immediate liquidity routing warning."""
    blueprint = unbundler.generate_transition_blueprint(
        parcel_id="GA-DOUGHERTY-003",
        acreage=8.0,
        title_status=TitleStatus.TAX_LIEN_AT_RISK,
        heir_count=1,
        botanical_net_income_usd=2000.00,
    )

    assert any("tax lien" in issue.lower() for issue in blueprint.blocking_issues)
    assert blueprint.recommended_entity_structure == "Single-Member Holding LLC with Transfer-on-Death Deed"


def test_vbe_gate_passes_fair_offer():
    """Verify VBE gate approves offers meeting or exceeding the pre-fiduciary equity floor."""
    result = validate_asset_transition_offer(
        offer_amount_usd=280000.00,
        earth_twin_appraised_value_usd=300000.00,  # 85% floor = 255,000
        five_year_unbundled_yield_usd=200000.00,    # 1.25x floor = 250,000
        is_heirs_property=False,
        independent_appraisal_verified=True,
    )

    assert result["gate_status"] == "PASSED"
    assert result["fiduciary_review_ready"] is True
    assert result["equity_protection_ratio"] == 1.1


def test_vbe_gate_blocks_predatory_lowball_offer():
    """Verify VBE gate blocks offers falling below either appraised or unbundled yield floors."""
    with pytest.raises(AssetDefenseGateError) as exc_info:
        validate_asset_transition_offer(
            offer_amount_usd=180000.00,
            earth_twin_appraised_value_usd=300000.00,
            five_year_unbundled_yield_usd=200000.00,
            is_heirs_property=False,
            independent_appraisal_verified=True,
        )

    assert "VBE GATE BLOCKED" in str(exc_info.value)
    assert "Split-Estate Unbundler" in str(exc_info.value)


def test_vbe_gate_blocks_unappraised_heirs_property():
    """Verify VBE gate halts heirs' property transfers lacking independent appraisal."""
    with pytest.raises(AssetDefenseGateError) as exc_info:
        validate_asset_transition_offer(
            offer_amount_usd=350000.00,
            earth_twin_appraised_value_usd=300000.00,
            five_year_unbundled_yield_usd=150000.00,
            is_heirs_property=True,
            independent_appraisal_verified=False,
        )

    assert "UPHPA standards" in str(exc_info.value)
