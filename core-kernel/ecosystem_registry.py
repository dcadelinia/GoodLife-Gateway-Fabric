from typing import Dict, List
from pydantic import BaseModel

class ConnectedRepositoryNode(BaseModel):
    repo_slug: str
    role: str
    consumes_api: List[str]
    sync_status: str = "active"

class EcosystemFederationRegistry:
    """Central registry linking GoodLife-Gateway-Fabric to satellite repos and portals."""

    def __init__(self):
        self.nodes: List[ConnectedRepositoryNode] = [
            ConnectedRepositoryNode(
                repo_slug="dcadelinia/GoodLife-Gateway-Fabric",
                role="Master Control Plane, 10-Layer Audit Engine & Prior-Art Core",
                consumes_api=["/api/audit-parcel", "/api/full-execution-packet", "/health"],
            ),
            ConnectedRepositoryNode(
                repo_slug="odynexaxis-web-edge",
                role="Public Marketing Surface & Client Intake Portal (odynexaxis.biz)",
                consumes_api=["/api/lookup-parcel", "/api/full-execution-packet"],
            ),
            ConnectedRepositoryNode(
                repo_slug="earthtwin-spatial-simulation",
                role="3D LiDAR, Hydrology & Corridor Simulation Worker",
                consumes_api=["/api/sector-blueprints/{sector}", "/api/audit-parcel"],
            ),
        ]

    def get_federation_map(self) -> Dict[str, object]:
        return {
            "hub": "GoodLife Gateway Fabric™ (OSAS-1)",
            "connected_nodes": [node.model_dump() for node in self.nodes],
            "total_active_nodes": len(self.nodes),
     
        }
