---

# 🚀 Monitoring Microservice with Prometheus, Grafana, Loki & Tempo

This project demonstrates how to set up a **containerized monitoring stack** for a sample microservice.
We use:

* **Service** – A simple FastAPI web service (exposes `/metrics` endpoint for Prometheus scraping).
* **Prometheus** – Collects metrics from the service and exporters.
* **Loki** – Centralized logging system.
* **Tempo** – Distributed tracing backend.
* **Grafana** – Visualization and monitoring dashboard (metrics, logs, and traces).

---

## 📂 Project Structure

```
.
├── service/
│   ├── main.py               # FastAPI application
│   ├── requirements.txt      # Python dependencies
│   └── Dockerfile            # Service container
│
├── prometheus/
│   └── prometheus.yml        # Prometheus scrape configuration
│
├── docker-compose.yml        # Orchestration for full stack
├── README.md                 # This file
```

---

## ⚡ Getting Started

### 1️⃣ Prerequisites

* [Docker](https://docs.docker.com/get-docker/) installed
* [Docker Compose](https://docs.docker.com/compose/) installed

Check with:

```bash
docker --version
docker compose version
```

---

### 2️⃣ Start the Stack

Run everything with one command:

```bash
docker compose up -d
```

This starts:

* FastAPI service ([http://localhost:8000](http://localhost:8000))
* Prometheus ([http://localhost:9090](http://localhost:9090))
* Grafana ([http://localhost:3000](http://localhost:3000), login: `admin` / `admin`)
* Loki ([http://localhost:3100](http://localhost:3100))
* Tempo ([http://localhost:3200](http://localhost:3200))

---

### 3️⃣ Verify Service

Open your service:

```
http://localhost:8000/
```

Test metrics endpoint:

```
http://localhost:8000/metrics
```

---

## 📊 Configuring Grafana

### Add Prometheus Data Source

1. In Grafana UI → **⚙️ Configuration → Data sources**
2. Click **Add data source → Prometheus**
3. Enter URL:

   ```
   http://prometheus:9090
   ```
4. Save & Test ✅

### Add Loki Data Source

1. **Add data source → Loki**
2. Enter URL:

   ```
   http://loki:3100
   ```
3. Save & Test ✅

### Add Tempo Data Source

1. **Add data source → Tempo**
2. Enter URL:

   ```
   http://tempo:3200
   ```
3. Save & Test ✅

---

## 📈 Example Queries (PromQL)

* **Request Rate**

  ```promql
  rate(http_requests_total[1m])
  ```

* **Request Duration (95th percentile)**

  ```promql
  histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))
  ```

* **CPU Usage**

  ```promql
  rate(container_cpu_usage_seconds_total[1m])
  ```

* **Logs (Loki)**
  In Grafana **Explore** → Select Loki → Run:

  ```
  {container="service"}
  ```

* **Traces (Tempo)**
  In Grafana → **Explore → Tempo** → search traces.

---

## 🎥 How to Demo 

1. **Start the stack**

   ```bash
   docker compose up -d
   ```

   Show containers running with:

   ```bash
   docker compose ps
   ```

2. **Generate traffic**
   Run:

   ```bash
   ab -n 100 -c 10 http://localhost:8000/
   ```

   (or use `curl` in a loop)

3. **Show metrics in Grafana**

   * Go to Grafana → Explore → Prometheus
   * Query `rate(http_requests_total[1m])`
   * Show live graph of traffic

4. **Show logs in Grafana**

   * Go to Explore → Loki
   * Search for `{container="service"}`
   * Show service logs

5. **Show traces in Grafana**

   * Go to Explore → Tempo
   * Show a trace from recent requests

6. **Wrap up** – Explain how metrics, logs, and traces work together.

---

## 🛠 Tech Stack

* **FastAPI** – Python microservice
* **Prometheus** – Metrics collection
* **Grafana** – Visualization
* **Loki** – Log aggregation
* **Tempo** – Distributed tracing
* **Docker Compose** – Orchestration

---

## ✅ Summary

This project sets up a **complete monitoring stack** for microservices.
You can easily extend it by adding more services, exporters, or custom dashboards.

---

