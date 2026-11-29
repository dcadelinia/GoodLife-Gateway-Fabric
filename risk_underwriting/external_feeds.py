import httpx
from typing import Dict, Any

class PublicTelemetryConnector:
    """
    Fetches live hydrological (USGS) and meteorological (NOAA/NWS) telemetry
    for automated spatial risk evaluation without manual JSON entry.
    """

    USGS_IV_URL = "https://usgs.gov"
    NWS_POINTS_URL = "https://weather.gov"

    def __init__(self, timeout: float = 8.0):
        self.timeout = timeout
        self.headers = {"User-Agent": "(GoodLifeGatewayFabric, david@odynexaxis.biz)"}

    def fetch_usgs_river_stage(self, site_code: str = "02352500") -> float:
        """
        Retrieves the latest river gage height (parameter 00065) in feet.
        Default site 02352500 = Flint River at Albany, GA.
        """
        params = {
            "format": "json",
            "sites": site_code,
            "parameterCd": "00065",
            "siteStatus": "all",
        }
        try:
            with httpx.Client(timeout=self.timeout) as client:
                resp = client.get(self.USGS_IV_URL, params=params)
                resp.raise_for_status()
                data = resp.json()
                time_series = data.get("value", {}).get("timeSeries", [])
                if time_series:
                    values = time_series[0].get("values", [{}])[0].get("value", [])
                    if values:
                        return float(values[-1]["value"])
        except Exception:
            pass
        return 0.0

    def fetch_noaa_conditions(self, lat: float, lon: float) -> Dict[str, Any]:
        """
        Queries NOAA/NWS active alerts and gridpoint forecast metadata for a coordinate.
        """
        result = {
            "active_weather_alerts": [],
            "upstream_flood_stage": False,
            "environmental_severity_index": 0.15,
        }
        try:
            with httpx.Client(timeout=self.timeout, headers=self.headers) as client:
                alert_resp = client.get(
                    "https://weather.gov",
                    params={"point": f"{lat:.4f},{lon:.4f}"},
                )
                if alert_resp.status_code == 200:
                    features = alert_resp.json().get("features", [])
                    events = [
                        f.get("properties", {}).get("event", "")
                        for f in features
                    ]
                    result["active_weather_alerts"] = events
                    if any("Flood" in e for e in events):
                        result["upstream_flood_stage"] = True
                        result["environmental_severity_index"] = 0.85
                    elif events:
                        result["environmental_severity_index"] = 0.55
        except Exception:
            pass
        return result

    def build_live_telemetry(
        self,
        lat: float,
        lon: float,
        usgs_site_code: str = "02352500",
        overrides: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        """
        Combines live USGS + NOAA signals with optional asset-specific overrides.
        """
        river_stage = self.fetch_usgs_river_stage(site_code=usgs_site_code)
        noaa_data = self.fetch_noaa_conditions(lat=lat, lon=lon)

        telemetry: Dict[str, Any] = {
            "latitude": lat,
            "longitude": lon,
            "flint_river_stage_ft": river_stage,
            "upstream_flood_stage": noaa_data["upstream_flood_stage"] or (river_stage >= 24.0),
            "environmental_severity_index": noaa_data["environmental_severity_index"],
            "active_weather_alerts": noaa_data["active_weather_alerts"],
        }
        if overrides:
            telemetry.update(overrides)
        return telemetry
    def apply_community_ground_truth(
        self,
        telemetry: Dict[str, Any],
        corroborated_reports: list[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        Enriches live USGS/NOAA telemetry with corroborated neighbor reports
        within ~1 mile, boosting corridor severity when hazards are verified on the ground.
        """
        if not corroborated_reports:
            telemetry["community_verified_alerts"] = []
            return telemetry

        codes = [r.get("observation_code", "") for r in corroborated_reports]
        telemetry["community_verified_alerts"] = list(set(codes))

        if "BLOCKED_HAZARD" in codes:
            telemetry["environmental_severity_index"] = max(
                telemetry.get("environmental_severity_index", 0.0), 0.90
            )
            telemetry["corridor_congestion_index"] = max(
                telemetry.get("corridor_congestion_index", 0.0), 0.85
            )
        elif "STANDING_WATER_MUD" in codes:
            telemetry["environmental_severity_index"] = max(
                telemetry.get("environmental_severity_index", 0.0), 0.72
            )
            telemetry["clay_runoff_slick_detected"] = True

        return telemetry
