# Incident 001 - Python Virtual Environment Creation Failure

## Incident Date

November 27, 2026

## Environment

- macOS 26.2
- Apple Silicon ARM64
- Homebrew Python 3.12.16

## Problem Statement

Python virtual environment creation failed during
pip bootstrapping through ensurepip.

The incomplete virtual environment did not contain
an activation script.

## Investigation

The ensurepip traceback identified a failure in
pip's truststore library while parsing the macOS version.

Diagnostic commands:

    python3.12 -m ensurepip --version
    python3.12 -c "import platform; print(platform.mac_ver())"
    python3.12 -c "import pyexpat; print(pyexpat.EXPAT_VERSION)"

The diagnostics revealed:

- Python returned empty macOS version information.
- The pyexpat module failed to import.
- A required symbol was missing from the loaded
  macOS Expat shared library.

## Root Cause

A shared library compatibility issue between the
Homebrew Python pyexpat extension and the macOS
Expat library.

## Remediation

Installed uv and provisioned an independent
Python runtime.

    brew install uv
    uv python install 3.12
    uv venv --clear --managed-python --python 3.12 --seed .venv
    source .venv/bin/activate

## Recovery Verification

- Python 3.12.16 available.
- pip successfully installed.
- Virtual environment activated.
- pyexpat imported successfully.
- macOS version detection returned 26.2.
- Application dependencies installed successfully.
- All five application tests passed.

## Preventive Actions

- Validate runtime and dependency compatibility.
- Use isolated and reproducible development environments.
- Verify application dependencies before deployment.
- Use standardized container images for deployment.
- Run automated tests as CI/CD quality gates.

## Incident Status

Resolved through an independently managed Python
runtime. The underlying Homebrew installation was
not repaired.
