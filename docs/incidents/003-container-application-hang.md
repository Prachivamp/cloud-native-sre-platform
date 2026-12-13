# Incident 003: Container Application Hang

## Incident Summary

- Date: 10 December 2026 (UTC)
- Environment: Local Docker production simulation
- Incident type: Controlled failure injection
- Service: cloud-native-api
- Container: cloud-native-api-v2
- Image: cloud-native-api:1.0.1
- Severity: SEV-2 (simulated)
- Status: Resolved

## Objective

Validate whether automated Docker health monitoring
can detect an application hang while the container
remains running.

## Initial State

- Container running successfully
- Health status: healthy
- HTTP health endpoint: 200 OK
- Failing streak: 0
- Restart count: 0

## Root Cause

The Gunicorn master and worker processes were
intentionally suspended using SIGSTOP.

This prevented application processes from handling
HTTP requests without terminating the container.

## Impact

- Application health probes timed out.
- The affected container became unresponsive.
- Docker continued reporting the container as running.
- No real production customers were affected.

## Detection Mechanism

Docker HEALTHCHECK was configured with:

- Endpoint: /health
- Probe interval: 10 seconds
- Probe timeout: 3 seconds
- Python network timeout: 2 seconds
- Startup grace period: 5 seconds
- Failure threshold: 3 consecutive failures

## Observed Evidence

During the first experiment:

- HTTP health probes returned exit code 1.
- Python reported TimeoutError: timed out.
- FailingStreak reached 2.
- Docker still reported the container as healthy.

During the second experiment:

Running=true
Status=unhealthy
FailingStreak=3
RestartCount=0

This confirmed that Docker detected the application
failure without automatically restarting the container.

## Recovery Procedure

1. Resume Gunicorn worker processes using SIGCONT.
2. Resume the Gunicorn master using SIGCONT.
3. Inspect Docker health status.
4. Validate the application using an HTTP request.

## Final Recovery Evidence

Running=true
Status=healthy
FailingStreak=0
RestartCount=0

HTTP/1.1 200 OK

{"service":"cloud-native-api","status":"healthy"}

Final HTTP validation:
10 December 2026, 21:21:39 UTC.

## Root Cause Analysis

The application was unavailable because its execution
was deliberately suspended, not because the container
had terminated.

Process availability alone was therefore insufficient
to determine application availability.

## Corrective Actions Implemented

- Automated HTTP health monitoring.
- Consecutive failure thresholding.
- Bounded health probe timeouts.
- Application-level recovery validation.
- Documented incident recovery procedure.

## Future Preventive Measures

- Kubernetes liveness and readiness probes.
- Automated container remediation.
- Prometheus metrics and Grafana dashboards.
- Application availability alerting.
- CPU and memory resource monitoring.
- Additional failure injection experiments.

## Lessons Learned

- Running does not necessarily mean healthy.
- Docker HEALTHCHECK detects application failures
  but does not automatically restart unhealthy containers.
- Consecutive failure thresholds reduce false positives.
- Recovery must be validated at the application level.
- Manual process recovery can restore service without
  restarting the entire container.

## Measurement Limitations

Exact failure detection time, recovery duration and
request failure rate were not measured.

The final verification timestamp must not be interpreted
as the actual recovery time.
