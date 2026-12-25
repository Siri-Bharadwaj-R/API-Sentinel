
# API Sentinel

### Stateful API Security & Business Logic Vulnerability Assessment Platform

API Sentinel is an API security assessment platform designed to identify and analyse security weaknesses in REST APIs through real HTTP interactions, evidence-based testing and reproducible security assessments.

## Project Vision

The goal is to develop an independent, reusable API security testing platform that helps developers and security professionals identify vulnerabilities in API authentication, authorisation, access control and business logic.

## Core Components

### 1. API Sentinel
The independent security assessment platform.

Planned capabilities:
- OpenAPI specification discovery and parsing
- API endpoint enumeration
- Authentication and authorisation testing
- Broken Object Level Authorisation (BOLA) detection
- Broken Function Level Authorisation (BFLA) testing
- Business logic and workflow security assessment
- Evidence collection and vulnerability verification
- Risk scoring and security reporting
- Regression testing

### 2. SecureBank Lab
A controlled banking REST API used as a real testing environment.

Planned capabilities:
- User registration and authentication
- Multiple user roles and permissions
- Account management
- Transaction and transfer workflows
- Intentionally vulnerable and secured endpoints
- Persistent database-backed application state

## Technology Stack

- Backend: Python, FastAPI
- HTTP testing: HTTPX
- Frontend: React
- Database: PostgreSQL (with SQLite for initial local development)
- Testing: Pytest
- API documentation: OpenAPI
- Version control: Git and GitHub
- Deployment: Docker

## Development Principles

- Real HTTP requests and responses.
- Real database-backed application state.
- No hardcoded vulnerability findings.
- Evidence-backed security conclusions.
- Reproducible tests.
- Secure development practices.
- Incremental development and genuine Git history.

## Project Structure

```text
API-Sentinel/
├── backend/
├── frontend/
├── securebank-lab/
├── docs/
├── tests/
├── README.md
├── .gitignore
└── .env.example
```

## Development Status

Project foundation initialised.

Implementation will proceed incrementally, with testing and documentation at each stage.

## Responsible Use

API Sentinel is intended for authorised security assessments and controlled testing environments. Only test systems for which permission has been obtained.
