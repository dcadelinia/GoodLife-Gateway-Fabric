from typing import Dict, Any
from datetime import datetime, timezone

class WorkforceReadinessMapper:
    """
    Translates everyday user community ground-truth participation and local
    spatial conditions into verifiable field-audit readiness credentials
    and job-site continuity advisories.
    """

    def generate_field_scout_credential(
        self,
        observer_alias: str,
        verified_check_ins: int,
        corroborated_count: int,
        region_tag: str = "SOWEGA-CORRIDOR",
    ) -> Dict[str, Any]:
        """
        Generates a portable readiness summary for everyday users seeking
        paid field verification, agricultural monitoring, or remote evaluation gigs.
        """
        accuracy_ratio = (
            round(corroborated_count / verified_check_ins, 2)
            if verified_check_ins > 0
            else 0.0
        )

        if verified_check_ins >= 15 and accuracy_ratio >= 0.70:
            tier = "TIER_3_CERTIFIED_FIELD_AUDITOR"
            eligible_tracks = [
                "Pre-Underwriting Property & Corridor Photo Verification",
                "Agricultural Soil & Hydrological Sensor Check-Ins",
                "Spatial AI Ground-Truth Data Labeling & QA",
            ]
        elif verified_check_ins >= 5:
            tier = "TIER_2_VERIFIED_NEIGHBOR_SCOUT"
            eligible_tracks = [
                "Local Corridor & Infrastructure Condition Reporting",
                "Spatial AI Ground-Truth Data Labeling & QA",
            ]
        else:
            tier = "TIER_1_COMMUNITY_CONTRIBUTOR"
            eligible_tracks = ["Community Corridor Check-Ins (Build 5+ to unlock gig tracks)"]

        return {
            "credential_type": "OSAS-1_FIELD_READINESS_RECORD",
            "observer_alias": observer_alias,
            "region_tag": region_tag,
            "issued_at_utc": datetime.now(timezone.utc).isoformat(),
            "verified_check_ins": verified_check_ins,
            "corroborated_accuracy": accuracy_ratio,
            "readiness_tier": tier,
            "eligible_work_tracks": eligible_tracks,
            "disclaimer": "Technical readiness record based on verified platform activity; not a state occupational license.",
     }
