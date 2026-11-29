import asyncio
import logging
import traceback
from datetime import datetime, timezone

# Import your existing control plane modules
import orchestrator
import telemetry

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger("GoodLifeDaemon")

CYCLE_INTERVAL_SECONDS = 60  # Adjust frequency of autonomous loops

async def run_autonomous_cycle():
    logger.info("Executing autonomous orchestration cycle...")
    # Trigger your orchestrator / VBE gate checks here
    if hasattr(orchestrator, "run_cycle"):
        await orchestrator.run_cycle()
    elif hasattr(orchestrator, "main"):
        orchestrator.main()

async def main_loop():
    logger.info("GoodLife Gateway Fabric 24/7 Daemon initialized.")
    while True:
        try:
            await run_autonomous_cycle()
            if hasattr(telemetry, "record_heartbeat"):
                telemetry.record_heartbeat(datetime.now(timezone.utc).isoformat())
        except Exception as e:
            logger.error(f"Cycle error encountered: {e}")
            logger.error(traceback.format_exc())
            # Wait briefly before retrying so it never crashes permanently
            await asyncio.sleep(10)
        
        await asyncio.sleep(CYCLE_INTERVAL_SECONDS)

if __name__ == "__main__":
    asyncio.run(main_loop())
import logging
from typing import List, Dict, Any
from risk_underwriting.modal_risk_engine import ModalRiskEngine

logger = logging.getLogger("goodlife.daemon.risk")
risk_engine = ModalRiskEngine()


def run_scheduled_risk_sweep(monitored_entities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Executes a 24/7 background spatial risk sweep across active insured assets,
    collateral parcels, corporate facilities, and live event venues.
    """
    flagged_alerts: List[Dict[str, Any]] = []

    for item in monitored_entities:
        try:
            result = risk_engine.evaluate_exposure(
                entity_id=item["entity_id"],
                profile_id=item["profile_id"],
                sub_sector=item["sub_sector"],
                spatial_telemetry=item["latest_telemetry"],
            )

            if result["gate_status"] == "HOLD_REVIEW":
                logger.warning(
                    f"[RISK_GATE_HOLD] Entity={result['entity_id']} "
                    f"Profile={result['profile_id']}/{result['sub_sector']} "
                    f"Score={result['composite_risk_score']} "
                    f"Impacts={[i['code'] for i in result['triggered_impacts']]}"
                )
                flagged_alerts.append(result)

        except Exception as exc:
            logger.error(f"[RISK_SWEEP_ERROR] Failed evaluating {item.get('entity_id')}: {exc}")

    return flagged_alerts
