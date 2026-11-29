from typing import List, Dict, Any
from pydantic import BaseModel

class ActionItem(BaseModel):
    step_number: int
    category: str
    action_title: str
    target_counterparty: str
    timeline_days: int
    draft_outreach_template: str

class AdvisorHandshakePacket(BaseModel):
    parcel_id: str
    executive_summary: str
    immediate_actions: List[ActionItem]
    required_licensed_professionals: List[str]

class ExecutionActionRouter:
    """Converts audit outputs into immediate next-step workflows and advisor handoff packets."""

    def generate_action_plan(self, audit_payload: Dict[str, Any]) -> AdvisorHandshakePacket:
        parcel_id = audit_payload.get("parcel_id", "UNKNOWN")
        total_val = audit_payload.get("summary_annual_unlocked_value_usd", 0.0)
        transition = audit_payload.get("asset_transition", {})
        botanical = audit_payload.get("botanical_valuation", {})
        grants = botanical.get("eligible_grant_programs", [])

        actions: List[ActionItem] = []
        pros: List[str] = ["Georgia Licensed Land Surveyor (Boundary & LiDAR Verification)"]

        # Step 1: Title & Entity Protection
        if transition.get("uphpa_protection_eligible"):
            pros.append("Georgia Real Estate & Heirs' Property Attorney")
            actions.append(
                ActionItem(
                    step_number=1,
                    category="Legal & Title Defense",
                    action_title="Initiate UPHPA Title Audit & Family LLC Consolidation",
                    target_counterparty="Estate & Heirs' Property Counsel",
                    timeline_days=14,
                    draft_outreach_template=(
                        f"Subject: Pre-Fiduciary Title Readiness Packet — Parcel {parcel_id}\n"
                        f"Requesting title chain verification and Family LLC operating agreement drafting "
                        f"under Georgia UPHPA standards to protect ${total_val:,.2f}/yr in projected parcel yield."
                    ),
                )
            )
        else:
            pros.append("Estate Planning Attorney & CPA")

        # Step 2: Grant & Conservation Tax Credit Filing
        if grants:
            pros.append("Certified Public Accountant (IRC 170(h) & CUVA Tax Specialist)")
            actions.append(
                ActionItem(
                    step_number=len(actions) + 1,
                    category="Non-Dilutive Grant & Tax Routing",
                    action_title=f"Submit Pre-Application for {grants[0]}",
                    target_counterparty="USDA / NRCS Local Service Center (Albany, GA)",
                    timeline_days=21,
                    draft_outreach_template=(
                        f"Subject: Producer Conservation & Specialty Crop Intake — Parcel {parcel_id}\n"
                        f"We have completed an OSAS-1 spatial and botanical baseline for Parcel {parcel_id} "
                        f"and request intake scheduling for: {', '.join(grants)}."
                    ),
                )
            )

        # Step 3: Commercial Off-Take / Co-Packer Dispatch
        actions.append(
            ActionItem(
                step_number=len(actions) + 1,
                category="Revenue & Supply Chain Activation",
                action_title="Lock Off-Take & Co-Packer Aggregation Slot",
                target_counterparty="Odynex Axis Logistics SOWEGA Aggregation Desk",
                timeline_days=10,
                draft_outreach_template=(
                    f"Subject: Harvest & Corridor Aggregation Enrollment — Parcel {parcel_id}\n"
                    f"Ready to enroll Parcel {parcel_id} into regional LTL pallet consolidation and "
                    f"botanical/commercial off-take routing."
                ),
            )
        )

        return AdvisorHandshakePacket(
            parcel_id=parcel_id,
            executive_summary=(
                f"Parcel {parcel_id} shows ${total_val:,.2f}/yr in unbundled multi-layer revenue and cost savings. "
                f"Follow the {len(actions)}-step execution sequence below with your licensed advisors."
            ),
            immediate_actions=actions,
            required_licensed_professionals=pros,
)
