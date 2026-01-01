from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest
import time
import logging


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


logger = logging.getLogger(__name__)


app = FastAPI()


REQUESTS = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "path", "status"]
)


LATENCY = Histogram(
    "http_latency_seconds",
    "Total latency request",
    ["path"]
)


@app.get("/health")
def health():
    with LATENCY.labels("/health").time():
        time.sleep(0.05)
        status = 200
        REQUESTS.labels("GET", "/health", status).inc()
        logger.info("Successful health")
        return {"health": "ok"}


@app.get("/")
def root():
    with LATENCY.labels("/").time():
        time.sleep(0.05)
        status = 200
        REQUESTS.labels("GET", "/", status).inc()
        logger.info("All right, not problems")
        return {"status": "ok"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
