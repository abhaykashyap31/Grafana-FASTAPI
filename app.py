from fastapi import FastAPI
import time, random, logging
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

# Logging
logging.basicConfig(
    filename="logs/app.log", 
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("fastapi-service")

app = FastAPI()

# Prometheus metrics
REQUEST_COUNT = Counter("request_count", "Total number of requests")
REQUEST_LATENCY = Histogram("request_latency_seconds", "Request latency in seconds")

@app.get("/hello")
def hello():
    REQUEST_COUNT.inc()
    start = time.time()
    time.sleep(random.uniform(0.1, 0.5))  # simulate latency
    latency = time.time() - start
    REQUEST_LATENCY.observe(latency)
    
    logger.info("Handled request in %.3f seconds", latency)
    return {"message": "Hello, world!", "latency": latency}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
