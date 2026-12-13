# Production-Ready Cloud-Native Application Platform

## Project Overview

A hands-on SRE and DevOps engineering project designed
to demonstrate cloud-native application deployment,
infrastructure automation, observability, CI/CD,
reliability engineering and production troubleshooting.

The project is being implemented incrementally using
production-oriented engineering practices.

## Current Implementation

- Python Flask REST API
- Isolated Python 3.12 virtual environment
- Dependency version pinning
- Application liveness and readiness endpoints
- Environment-based application configuration
- Application logging
- Automated testing using Pytest
- Readiness failure simulation
- Regression detection and recovery testing

## Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Application and automation | Implemented |
| Flask | REST API | Implemented |
| Pytest | Automated testing | Implemented |
| Git | Version control | Implemented |
| Bash | Automation | In progress |
| Docker | Containerization | Planned |
| Kubernetes | Container orchestration | Planned |
| Terraform | Infrastructure as code | Planned |
| AWS | Cloud infrastructure | Planned |
| Jenkins | CI/CD automation | Planned |
| Prometheus | Metrics and alerting | Planned |
| Grafana | Observability dashboards | Planned |

## Application Endpoints

| Endpoint | Description | HTTP Status |
|---|---|---|
| GET / | Application information | 200 |
| GET /health | Liveness check | 200 |
| GET /ready | Readiness check | 200 or 503 |

## Local Development Setup

Prerequisites:
- Python 3.12
- pip
- Git

Create and activate a virtual environment:

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-dev.txt

Alternatively, use uv-managed Python:

    uv python install 3.12
    uv venv --managed-python --python 3.12 --seed .venv
    source .venv/bin/activate
    python -m pip install -r requirements-dev.txt

## Run the Application

    python app/main.py

## Application Configuration

| Variable | Default |
|---|---|
| SERVICE_NAME | cloud-native-api |
| APP_VERSION | 1.0.0 |
| APP_ENV | development |
| PORT | 8080 |
| HOST | 127.0.0.1 |
| LOG_LEVEL | INFO |
| IS_READY | true |

Example staging configuration:

    APP_ENV=staging PORT=9090 IS_READY=false python app/main.py

## Test the Application

    curl -i http://127.0.0.1:8080/
    curl -i http://127.0.0.1:8080/health
    curl -i http://127.0.0.1:8080/ready

## Automated Testing

    python -m pytest -v

Current test scenarios:

- Application information endpoint
- Liveness endpoint
- Successful readiness check
- Failed readiness check
- Invalid endpoint handling

All five automated tests passed successfully.

## Reliability Engineering

Controlled failure scenarios implemented:

1. Readiness failure while application remains alive.
2. Application regression detected through automated tests.
3. Recovery verification using automated testing.

## Project Roadmap

- [x] Development environment setup
- [x] Python application development
- [x] Liveness and readiness checks
- [x] Application logging
- [x] Environment-based configuration
- [x] Automated application testing
- [x] Regression detection and recovery
- [ ] Docker containerization
- [ ] Docker Compose
- [ ] Kubernetes deployment
- [ ] Terraform infrastructure provisioning
- [ ] Jenkins CI/CD pipeline
- [ ] Prometheus and Grafana integration
- [ ] Production-style incident simulations


## Production Application Server - Gunicorn

The Flask application is served using Gunicorn, a
production-capable Python WSGI HTTP server.

### Application Architecture

```mermaid
flowchart TD
    A[HTTP Client] --> B[Gunicorn Listening Socket]
    M[Gunicorn Master] -. Supervises .-> C[Worker 1]
    M -. Supervises .-> D[Worker 2]
    B --> C
    B --> D
    C --> E[Flask Application Instance]
    D --> F[Flask Application Instance]
```

### Start the Application

```bash
source .venv/bin/activate
uv pip install -r requirements-dev.txt
gunicorn -c gunicorn.conf.py app.main:app
```

### Gunicorn Configuration

| Parameter | Default Value |
|-----------|---------------|
| Bind Address | 127.0.0.1:8000 |
| Workers | 2 |
| Worker Class | sync |
| Worker Timeout | 30 seconds |
| Graceful Timeout | 30 seconds |
| Access Logging | stdout |
| Error Logging | stderr |

### Environment Variables

| Variable | Default | Purpose |
|----------|---------|---------|
| GUNICORN_BIND | 127.0.0.1:8000 | Server binding |
| WEB_CONCURRENCY | 2 | Number of workers |

Example runtime configuration override:

```bash
WEB_CONCURRENCY=4 gunicorn -c gunicorn.conf.py app.main:app
```

### Configuration Validation

```bash
gunicorn --check-config -c gunicorn.conf.py app.main:app
```

### Application Health Verification

```bash
curl -i http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/ready
```

### Automated Testing

```bash
python -m pytest -v
```

Latest local test results:

- Total tests: 5
- Passed: 5
- Failed: 0
- Execution time: 0.11 seconds
- Exit code: 0

### Reliability and Resilience Testing

The following scenarios have been practically validated:

- Gunicorn master-worker process architecture.
- Multiple worker processes.
- Liveness and readiness endpoints.
- Unexpected worker termination using SIGKILL.
- Automatic worker replacement.
- Post-recovery application health.
- Orderly shutdown using SIGTERM.
- Environment-based worker configuration.
- Configuration validation and regression testing.

During a controlled worker failure experiment,
Gunicorn automatically replaced the terminated worker
without restarting the master process.

Application health was verified after recovery.
Continuous availability during failure was not measured.

### Incident Reports

- [Incident 001 - Python Runtime Failure](docs/incidents/001-python-runtime-failure.md)
- [Incident 002 - Gunicorn Worker Failure](docs/incidents/002-gunicorn-worker-failure.md)


---

## Docker Containerization

The application is packaged into a lightweight,
production-style Docker image using Python 3.12 Slim,
Flask and Gunicorn.

### Container Architecture

```mermaid
flowchart TD
    A[HTTP Client] --> B[Docker Published Port]
    B --> C[Gunicorn Master]
    C --> D[Worker 1]
    C --> E[Worker 2]
    D --> F[Flask Application]
    E --> F
    F --> G[Liveness Endpoint]
    F --> H[Readiness Endpoint]
    I[Docker HEALTHCHECK] --> G
    J[Linux Cgroups] --> C
    J --> D
    J --> E
```

### Container Features

- Linux ARM64 architecture
- Lightweight Python Slim base image
- Dedicated non-root user with UID/GID 10001
- Production-only Python dependencies
- Gunicorn master-worker architecture
- Environment-based application configuration
- Automated HTTP health checks
- CPU, memory and PID resource restrictions
- Configurable automatic restart policies
- Optimized Docker build caching
- Secure build context exclusions

### Build the Docker Image

```bash
docker build -t cloud-native-api:1.0.1 .
```

### Run the Application

The following command assumes host port 8000 is available.

```bash
docker run -d \
  --name cloud-native-api \
  --cpus=0.5 \
  --memory=128m \
  --memory-reservation=96m \
  --memory-swap=128m \
  --pids-limit=64 \
  --restart=unless-stopped \
  -p 127.0.0.1:8000:8000 \
  cloud-native-api:1.0.1
```

Resource settings are experimental and require
additional load testing before production use.

### Application Validation

```bash
curl -i http://127.0.0.1:8000/
curl -i http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/ready
```

### Container Monitoring and Troubleshooting

```bash
docker ps
docker logs --tail 50 cloud-native-api
docker stats --no-stream cloud-native-api
docker inspect cloud-native-api
docker top cloud-native-api
docker exec cloud-native-api id
docker exec cloud-native-api cat /sys/fs/cgroup/cpu.stat
docker exec cloud-native-api cat /sys/fs/cgroup/memory.events
```

### Automated Health Monitoring

| Parameter | Configuration |
|---|---|
| Endpoint | /health |
| Interval | 10 seconds |
| Timeout | 3 seconds |
| Startup grace period | 5 seconds |
| Failure threshold | 3 consecutive failures |

Docker HEALTHCHECK detects application failures.
It does not automatically restart unhealthy containers.

### Container Security

- Non-root application execution
- Restricted Linux filesystem permissions
- Minimal production dependencies
- Sensitive file exclusions through .dockerignore
- Localhost-only published ports for local testing
- Explicit resource restrictions

Filesystem permission tests verified that the
application user could write to /tmp but could
not create files inside /etc.

### Reliability and Failure Injection

| Experiment | Verified Result |
|---|---|
| Gunicorn worker failure | Automatic worker replacement |
| Application hang | Unhealthy status after three failed probes |
| Application recovery | Healthy status restored without restart |
| CPU saturation | Linux cgroup throttling |
| Memory exhaustion | OOMKilled=true, exit code 137 |
| Graceful process termination | Automatic container restart |
| Abrupt process termination | Automatic container restart |
| Post-recovery HTTP validation | HTTP 200 OK |

### Performance and Optimization Results

| Metric | Observed Result |
|---|---|
| Docker image disk usage | 218 MB |
| Docker image content size | 46.5 MB |
| Unchanged build cache reuse | 6/6 steps |
| Modified application build cache reuse | 4/6 steps |
| CPU stress test duration | 20.05 seconds |
| CPU stress process utilization | 44.99% |
| Throttled enforcement periods | 201/201 |
| API latency test success | 16/16 requests |
| Application regression tests | 5/5 passed |
| Test execution time | 0.12 seconds |
| Production dependency check | Passed |

These measurements represent controlled local experiments,
not comprehensive production benchmarks or availability SLAs.

### Development and Production Dependencies

- requirements.txt: Production runtime dependencies
- requirements-dev.txt: Production and development dependencies

Install development dependencies:

```bash
uv pip install -r requirements-dev.txt
```

Run regression tests:

```bash
.venv/bin/python -m pytest -v
```

Validate production dependencies:

```bash
docker run --rm --entrypoint python cloud-native-api:1.0.1 -m pip check
```

### Incident Reports and Root Cause Analysis

- [Incident 001: Python Runtime Failure](docs/incidents/001-python-runtime-failure.md)
- [Incident 002: Gunicorn Worker Failure](docs/incidents/002-gunicorn-worker-failure.md)
- [Incident 003: Container Application Hang](docs/incidents/003-container-application-hang.md)
- [Incident 004: Resource Exhaustion and Recovery](docs/incidents/004-resource-exhaustion-and-recovery.md)

### Future Enhancements

- Docker Compose multi-container architecture
- Kubernetes deployments and services
- Kubernetes liveness and readiness probes
- Jenkins CI/CD automation
- Container vulnerability scanning
- Terraform infrastructure provisioning
- Prometheus metrics and Grafana dashboards
- SLI, SLO and error budget monitoring

