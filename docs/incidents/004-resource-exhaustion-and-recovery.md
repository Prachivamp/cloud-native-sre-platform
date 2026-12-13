# Incident 004: Resource Exhaustion and Container Recovery

## Summary

- Environment: Local Docker production simulation
- Service: cloud-native-api
- Image: cloud-native-api:1.0.1
- Architecture: Linux ARM64
- Incident type: Controlled failure injection
- Status: Resolved

## Objectives

- Validate Linux cgroup resource enforcement.
- Investigate CPU saturation and throttling.
- Simulate memory exhaustion and OOM termination.
- Verify automatic container recovery.
- Distinguish resource failures from process crashes.

## Resource Configuration

Resource-limited application container:

- CPU limit: 0.5 CPU
- Memory limit: 128 MiB
- Memory reservation: 96 MiB
- Swap allowance: 0 MiB
- PID limit: 64

## Linux Cgroup Validation

cpu.max: 50000 100000
memory.max: 134217728
memory.low: 100663296
memory.swap.max: 0
pids.max: 64

All intended resource limits were verified directly
through Linux cgroups v2.

## Experiment 1: CPU Saturation

A time-bounded Python workload generated continuous
CPU demand inside the resource-limited container.

Observed results:

- Wall time: 20.05 seconds
- Python CPU time: 9.02 seconds
- CPU utilization: 44.99%
- Completed iterations: 45,699,078
- CPU enforcement periods: 201
- Throttled periods: 201
- Throttling percentage: 100%
- Total container CPU usage increase: 10.028 seconds
- Container health after experiment: healthy

The Linux kernel successfully enforced the CPU quota.

## Experiment 2: API Latency Under CPU Contention

Normal conditions:

- Average latency: 8.80 ms
- Maximum latency: 26.21 ms
- Successful requests: 8/8

During intentional CPU stress:

- Average latency: 3.81 ms
- Maximum latency: 9.02 ms
- Successful requests: 8/8

All 16 HTTP requests returned status 200.

The small sample showed no observed latency degradation.
These results do not establish that CPU stress improves
application performance.

## Experiment 3: Memory Exhaustion

A disposable Python container was configured with:

- Memory limit: 64 MiB
- Swap allowance: 0 MiB

The Python script progressively allocated memory
in blocks of 8 MiB.

Last successful allocation: 56 MiB.

Final container state:

Status=exited
OOMKilled=true
ExitCode=137

The kernel terminated the Python process after
memory exhaustion.

Exit code 137 alone is insufficient to diagnose OOM.
The OOMKilled flag provided confirming evidence.

## Experiment 4: Graceful Container Recovery

Restart policy: unless-stopped

The Gunicorn master received SIGTERM.

Observed timeline on 13 December 2026 (UTC):

15:20:25 - SIGTERM received and workers exiting
15:20:26 - Gunicorn master shutdown
15:20:28 - Gunicorn restarted
15:20:32 - First recorded successful health probe
15:22:05 - External HTTP validation returned 200

Restart count increased from 0 to 1.

The container ID remained unchanged.

## Experiment 5: Abrupt Process Crash

A separate crash-testing container was configured with:

- Docker init process
- Restart policy: on-failure:3
- CPU limit: 0.5 CPU
- Memory limit: 128 MiB

The Gunicorn master was terminated using SIGKILL.

Observed recovery:

Running=true
Health=healthy
RestartCount=1

External HTTP validation returned 200 OK.

Historical Docker lifecycle events were unavailable.
The previous process exit code was not independently
verified.

## Root Cause Analysis

CPU saturation was caused by an intentionally
CPU-intensive Python workload exceeding the available
CPU execution budget.

Memory exhaustion was caused by deliberate progressive
memory allocation beyond the container's capacity.

Container restarts were triggered by intentional
termination of the Gunicorn master in separate tests.

These were independent controlled experiments,
not a single cascading production incident.

## Impact

- CPU execution was throttled.
- The disposable memory-testing container terminated.
- Application containers restarted during recovery tests.
- No real production customers were affected.

## Corrective and Preventive Measures

- CPU and memory resource restrictions.
- Automated application health checks.
- Appropriate container restart policies.
- Non-root container execution.
- Application-level recovery verification.
- Future resource monitoring and alerting.
- Future Kubernetes resource requests and limits.

## Lessons Learned

- CPU exhaustion and memory exhaustion behave differently.
- Healthy containers can experience CPU throttling.
- Exit code 137 does not always indicate an OOM kill.
- Docker health checks do not automatically restart
  unhealthy but running containers.
- Restart policies provide recovery after process exits.
- Recovery should be validated using HTTP requests.

## Measurement Limitations

- Resource limits are experimental, not production sizing.
- Latency testing used only eight requests per scenario.
- Unrestricted CPU stress results were not recorded.
- Exact application downtime was not measured.
- Abrupt crash exit code was not independently verified.
- Restart retry exhaustion was not tested.
- Automatic recovery following an OOM kill was not tested.

## Final Validation

Application regression tests: 5/5 passed.
Test execution time: 0.12 seconds.
Production dependency check: No broken requirements found.
Cloud expenditure: Zero.
