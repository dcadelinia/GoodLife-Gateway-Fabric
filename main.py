import logging
import os
import threading
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Any, Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from autonomous_daemon import start_background_daemon
from orchestrator import MultiAgentOrchestrator
from vbe import verify_safety_gate

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("goodlife.control_plane")

stop_event = threading.Event()
orchestrator = MultiAgentOrchestrator()


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing GoodLife Gateway Fabric™ Autonomous Control Plane...")
    daemon_thread = threading.Thread(
        target=start_background_daemon,
        args=(stop_event,),
        daemon=True,
        name="autonomous-control-daemon",
    )
    daemon_thread.start()
    yield
    logger.info("Shutting down GoodLife Gateway Fabric™ Control Plane...")
    stop_event.set()
    daemon_thread.join(timeout=5)


app = FastAPI(
    title="GoodLife Gateway Fabric™ Control Plane",
    description="Pre-Fiduciary Spatial Coordination Layer & Multi-Agent Matrix (OSAS-1™)",
    version="1.0.0",
    lifespan=lifespan,
)


class CoordinationPayload(BaseModel):
    corridor_id: str = Field(..., description="Unique spatial corridor identifier")
    asset_class: str = Field(..., description="Target infrastructure or parcel class")
    telemetry: Dict[str, Any] = Field(default_factory=dict)


@app.get("/")
def root():
    return {
        "service": "GoodLife Gateway Fabric™",
        "standard": "OSAS-1™",
        "status": "operational",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "layer": "autonomous-control-plane",
        "environment": os.getenv("FLY_APP_NAME", "local"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.post("/api/v1/coordinate")
def coordinate_corridor(request: CoordinationPayload):
    gate_passed, reason = verify_safety_gate(request.model_dump())
    if not gate_passed:
        logger.warning(f"VBE safety gate blocked corridor {request.corridor_id}: {reason}")
        raise HTTPException(status_code=422, detail=f"VBE Safety Gate Rejected: {reason}")

    result = orchestrator.coordinate(
        corridor_id=request.corridor_id,
        asset_class=request.asset_class,
        telemetry=request.telemetry,
    )
    return result


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8080"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
