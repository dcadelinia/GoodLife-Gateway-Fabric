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
