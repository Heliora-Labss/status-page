# Health checks for the Heliora Labss stack.
import httpx

CHECKS = {
    "edge-gateway": "http://edge-gateway.heliora.internal/healthz",
    "telemetry-ingest": "http://telemetry-ingest.heliora.internal/healthz",
    "control-api": "https://api.heliora.internal/v1/health",
    "auth-service": "https://auth.heliora.internal/health",
}


def check_all(timeout: float = 2.0) -> dict:
    # Run every health check; returns {service: ok}
    out = {}
    for name, url in CHECKS.items():
        try:
            r = httpx.get(url, timeout=timeout)
            out[name] = r.status_code == 200
        except httpx.HTTPError:
            out[name] = False
    return out


def check_one(name: str) -> bool:
    # Check a single named service.
    url = CHECKS.get(name)
    if not url:
        raise KeyError(f"unknown service {name}")
    return check_all().get(name, False)
