
# API Sentinel — Technical Architecture

## 1. Project Overview

API Sentinel is a stateful API security and business logic vulnerability assessment platform.

It is designed to assess authorised REST APIs using real HTTP interactions, structured security tests, evidence collection and reproducible findings.

The platform is independent of its testing environment and will eventually support external authorised APIs.

## 2. System Components

### 2.1 API Sentinel

The primary product.

Responsibilities:
- Manage authorised API targets.
- Import and parse OpenAPI specifications.
- Discover API endpoints.
- Configure test identities.
- Execute security assessments.
- Analyse HTTP responses.
- Identify and classify vulnerabilities.
- Collect evidence.
- Calculate risk scores.
- Generate reports.
- Perform regression testing.

### 2.2 SecureBank Lab

An independent banking REST API used as a controlled security testing target.

Responsibilities:
- User registration and authentication.
- Role-based access control.
- Account management.
- Transaction management.
- Money transfer workflows.
- Persistent database operations.
- Vulnerable and patched endpoint implementations.
- OpenAPI specification generation.

### 2.3 Frontend

A React and TypeScript application providing:
- Dashboard.
- Target management.
- Scan configuration.
- Scan progress.
- Findings.
- Evidence inspection.
- Risk analysis.
- Reports.
- Regression history.

## 3. Technology Stack

- Python
- FastAPI
- HTTPX
- React
- TypeScript
- PostgreSQL
- SQLAlchemy
- Pydantic
- Pytest
- OpenAPI
- Docker

SQLite may be used for isolated early development and tests.

## 4. High-Level Architecture

The frontend communicates with the API Sentinel backend.

The backend coordinates assessments and communicates with authorised target APIs over HTTP.

SecureBank Lab runs independently and maintains its own application state and database.

The scanner must not directly access the SecureBank database to determine vulnerabilities. It must assess the target through its API interface.

## 5. Security Assessment Workflow

1. User registers an authorised API target.
2. User supplies an OpenAPI specification or API base URL.
3. API Sentinel discovers available endpoints.
4. User configures authorised test identities.
5. Scanner executes selected security tests.
6. Target API processes actual HTTP requests.
7. Scanner analyses actual responses.
8. Evidence is collected and findings are classified.
9. Risk scores are calculated.
10. Reports are generated.
11. Vulnerabilities can be retested through regression assessments.

## 6. Planned Security Testing

- Broken Object Level Authorisation (BOLA).
- Broken Function Level Authorisation (BFLA).
- Authentication weaknesses.
- Excessive data exposure.
- Security misconfiguration.
- Rate limiting weaknesses.
- Business logic vulnerabilities.
- Stateful workflow weaknesses.

## 7. Evidence and Finding Integrity

Every finding must be based on actual assessment evidence.

Findings should contain:
- Target endpoint.
- HTTP method.
- Test identity or role.
- Test description.
- Relevant request and response evidence.
- Detection rationale.
- Severity.
- Confidence.
- Reproduction guidance.

The scanner must distinguish confirmed vulnerabilities from suspected issues and inconclusive tests.

No predetermined findings or hardcoded vulnerability results are permitted.

## 8. Design Principles

- Independent scanner and target applications.
- Real HTTP-based assessment.
- Evidence-driven detection.
- Reproducible security tests.
- Safe and authorised testing.
- Modular architecture.
- Clear separation of concerns.
- Automated testing.
- Maintainable documentation.

## 9. Development Strategy

Development will proceed incrementally.

Each major component will be implemented, tested, documented and committed to Git before proceeding to the next stage.

The controlled SecureBank environment will validate scanner behaviour, while additional authorised APIs will be used to evaluate generalisability.
