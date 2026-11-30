# Incident 002 - Gunicorn Worker Failure and Automatic Recovery

## Incident Summary

- Date: 30 November 2026
- Environment: Local development
- Service: cloud-native-api
- Application Server: Gunicorn 27.0.1
- Incident Type: Controlled failure simulation
- Status: Resolved

## Objective

Validate automatic worker recovery when an application
worker unexpectedly terminates.

## Initial System State

- Master PID: 91440
- Worker 1 PID: 91445
- Worker 2 PID: 91446
- Configured Workers: 2
- Listening Address: 127.0.0.1:8000
- Liveness Status: HTTP 200
- Readiness Status: HTTP 200

## Failure Injection

The following command was executed to simulate an
unexpected worker crash:

    kill -9 91445

SIGKILL immediately terminated the selected worker
without allowing graceful cleanup.

## Incident Timeline (IST)

| Time | Event |
|------|-------|
| 17:24:39 | Liveness check returned HTTP 200 |
| 17:25:05 | Readiness check returned HTTP 200 |
| 17:29:02 | Worker 91445 terminated |
| 17:29:02 | Replacement worker 92475 started |
| 17:30:03 | Post-recovery health check returned HTTP 200 |
| 17:35:30 | Master received SIGTERM |
| 17:35:31 | Master shutdown completed |

## Failure Evidence

    Worker (pid:91445) was sent SIGKILL! Perhaps out of memory?
    Booting worker with pid: 92475

## Root Cause Analysis

The worker was deliberately terminated using SIGKILL
as part of a controlled resilience experiment.

Although Gunicorn suggested a possible out-of-memory
condition, the confirmed cause was manual failure injection.

No actual memory exhaustion was established.

## Automatic Recovery

Gunicorn detected the terminated worker and automatically
spawned a replacement to maintain the desired worker count.

| Component | Before | After |
|-----------|--------|-------|
| Master | 91440 | 91440 |
| Worker 1 | 91445 | 92475 |
| Worker 2 | 91446 | 91446 |
| Worker Count | 2 | 2 |

No manual application server restart was required.

## Post-Recovery Validation

    curl -i http://127.0.0.1:8000/health

Response:

    HTTP/1.1 200 OK
    {"service":"cloud-native-api","status":"healthy"}

## Impact and Limitations

- One worker was intentionally terminated.
- The master and surviving worker remained running.
- Application health was verified after recovery.
- Continuous availability during failure was not measured.
- Exact recovery time and failed request count were not measured.

## Additional Validation

- Orderly shutdown using SIGTERM verified.
- Persistent Gunicorn configuration validated.
- Environment-based worker count override verified.
- Automated regression tests: 5 passed.
- Test execution time: 0.11 seconds.
- Test exit code: 0.

## Preventive and Reliability Measures

- Maintain multiple application workers.
- Monitor application health and readiness.
- Monitor worker exits and restart frequency.
- Investigate unexpected SIGKILL events.
- Implement container-level health checks.
- Introduce resource monitoring and alerting.
- Perform continuous availability testing during future
  failure simulations.

## Lessons Learned

- Process supervision enables automatic worker recovery.
- Log messages must be correlated with actual evidence.
- Process recovery alone does not guarantee service health.
- Post-recovery application validation is essential.
- Controlled shutdown and forced termination behave differently.
