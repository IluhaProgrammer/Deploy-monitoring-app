from fastapi.testclient import TestClient
from prometheus_client import REGISTRY
from app.main import app


client = TestClient(app)


def get_metric_value(metric_name, labels):
    return REGISTRY.get_sample_value(f"{metric_name}", labels)


def test_health_endpoint_updates_metrics():
    metric_before = get_metric_value("http_requests_total", {
        "method": "GET",
        "path": "/health",
        "status": "200"
    }) or 0

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"health": "ok"}

    metric_after = get_metric_value("http_requests_total", {
        "method": "GET",
        "path": "/health",
        "status": "200"
    })
    assert metric_after == metric_before + 1


def test_root_latency_metric():
    client.get("/")

    count_value = REGISTRY.get_sample_value(
        "http_latency_seconds_count", {"path": "/"})
    assert count_value >= 1
