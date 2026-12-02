# Automated Embedded Build Environment using AWS EKS and CI/CD

## 1. Project Overview

This project demonstrates an automated and scalable embedded firmware
build environment using Docker, GitHub Actions, AWS EKS, Helm, Argo CD,
and Karpenter.

The objective is to create standardized Docker-based embedded build
environments and execute firmware build workloads on Kubernetes.

Developers can use versioned and approved Docker images containing
required compilers, SDKs, libraries, and build dependencies.

## 2. Project Architecture

Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions (CI)
    |
    +--> Unit Testing
    |
    +--> Docker Image Testing
    |
    +--> Coverity Analysis
    |
    +--> Trivy Security Scanning
    |
    +--> BDBA Security Analysis
    |
    v
Docker Hub
    |
    v
GitOps Repository
    |
    v
Argo CD + Helm
    |
    v
AWS EKS
    |
    +--> Embedded Firmware Build Workloads
    |
    v
Karpenter
    |
    v
EC2 Worker Nodes

CloudWatch provides monitoring and logging.

## 3. Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Source Control | GitHub | Store project source code |
| CI/CD | GitHub Actions | Automate CI pipelines |
| Containerization | Docker | Create embedded build images |
| Container Registry | Docker Hub | Store approved versioned images |
| Unit Testing | Python / Pytest | Validate scripts and build logic |
| Static Analysis | Coverity | Identify code quality issues |
| Security Scanning | Trivy | Scan container vulnerabilities |
| Binary Analysis | Black Duck BDBA | Analyze binary dependencies |
| Orchestration | AWS EKS | Execute build workloads |
| Deployment Packaging | Helm | Package Kubernetes deployments |
| GitOps | Argo CD | Synchronize Git configuration |
| Node Provisioning | Karpenter | Automatically provision EC2 nodes |
| Monitoring | CloudWatch | Monitor logs and infrastructure |

## 4. CI Workflow

1. Developer pushes changes to GitHub.
2. GitHub Actions starts the CI pipeline.
3. Unit tests and Docker image tests execute.
4. Coverity, Trivy, and BDBA security analysis runs.
5. Approved Docker images are tagged and pushed to Docker Hub.

## 5. CD Workflow

1. GitOps configuration references an approved Docker image version.
2. Argo CD monitors the GitOps repository.
3. Helm defines the Kubernetes deployment configuration.
4. Argo CD synchronizes the configuration with AWS EKS.
5. EKS executes embedded firmware build workloads.
6. Karpenter provisions or removes EC2 worker nodes based on workload requirements.

## 6. Monitoring

AWS CloudWatch is used for infrastructure monitoring, logs, and operational visibility.

## 7. Project Implementation Plan

- Phase 1: Local Environment Verification
- Phase 2: GitHub Repository Creation
- Phase 3: Docker Embedded Build Environment
- Phase 4: Unit Testing and Docker Testing
- Phase 5: GitHub Actions CI Pipeline
- Phase 6: Security and Static Analysis Integration
- Phase 7: Docker Hub Integration
- Phase 8: AWS EKS Setup
- Phase 9: Helm and Argo CD GitOps Deployment
- Phase 10: Karpenter Node Provisioning
- Phase 11: CloudWatch Monitoring
- Phase 12: End-to-End Validation

## 8. Project Status

### Completed Phases

- Phase 1: Local Environment Verification
- Phase 2: GitHub Repository Creation
- Phase 3: Docker Embedded Build Environment

### Phase 3 Implementation Details

- Base OS: Ubuntu 24.04
- Cross Compiler: ARM GCC 13.2.1
- Target Architecture: ARM Cortex-M4
- Build System: CMake and Ninja
- Containerization: Docker multi-stage build
- Generated Artifacts: ARM ELF and BIN firmware files

### Docker Build Verification

- Builder image size: Approximately 1.36 GB
- Final artifact image size: Approximately 117 MB
- ARM ELF architecture verified
- Firmware binary size verified
- Artifact checksums verified
- Docker image history verified
- Multi-stage build verified

### Next Phase

Phase 4: Unit Testing and Docker Testing using Python and Pytest.
