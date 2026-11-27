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
    python -m pip install -r requirements.txt

Alternatively, use uv-managed Python:

    uv python install 3.12
    uv venv --managed-python --python 3.12 --seed .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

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

