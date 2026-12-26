
# API Sentinel — Development Roadmap

## Project Objective

Build a reusable API security assessment platform capable of discovering, testing, analysing and reporting security weaknesses in authorised REST APIs.

The platform will be validated using SecureBank Lab, an independent database-backed banking API.

---

## Phase 1 — Project Foundation

Objectives:
- Establish repository structure.
- Define architecture and development standards.
- Configure Python environments.
- Configure backend dependencies.
- Establish automated testing.

Deliverables:
- Documented project architecture.
- Backend application skeleton.
- Dependency configuration.
- Initial automated tests.

Exit criteria:
- Application starts successfully.
- Automated tests execute successfully.
- Project configuration is reproducible.

## Phase 2 — SecureBank Lab

Objectives:
- Build an independent REST API.
- Implement persistent database storage.
- Implement user registration and authentication.
- Introduce user roles and permissions.
- Implement account and transaction workflows.
- Create vulnerable and patched endpoint variants.

Deliverables:
- Working banking API.
- Database models and migrations.
- Authentication system.
- OpenAPI documentation.
- Test accounts and reproducible test data.

Exit criteria:
- Users can register and authenticate.
- Database-backed operations work.
- Vulnerable and patched behaviours can be demonstrated through HTTP.
- Automated application tests pass.

## Phase 3 — API Discovery

Objectives:
- Accept API base URLs.
- Import OpenAPI specifications.
- Parse paths, methods, parameters and schemas.
- Build an endpoint inventory.
- Identify supported authentication mechanisms.

Deliverables:
- Target management.
- OpenAPI parser.
- Endpoint inventory.
- Discovery results.

Exit criteria:
- Sentinel correctly discovers endpoints from SecureBank.
- Invalid specifications are handled safely.
- Discovery results are reproducible.

## Phase 4 — Authentication and Test Identity Management

Objectives:
- Configure multiple authorised test identities.
- Support bearer tokens and API keys.
- Manage test credentials securely.
- Associate identities with roles.
- Handle authentication failures and token expiry.

Deliverables:
- Authentication profiles.
- Test identity management.
- Credential handling.
- Authentication test framework.

Exit criteria:
- Sentinel can authenticate as multiple test users.
- Credentials are not exposed in logs or reports.

## Phase 5 — Security Testing Engine

Objectives:
- Build a reusable HTTP request engine.
- Implement controlled security test execution.
- Support object-level authorisation testing.
- Support function-level authorisation testing.
- Analyse response content and access behaviour.

Deliverables:
- HTTP execution engine.
- BOLA detection tests.
- BFLA detection tests.
- Excessive data exposure checks.
- Authentication weakness checks.

Exit criteria:
- Tests use actual HTTP requests and responses.
- Findings have reproducible evidence.
- Inconclusive tests are not reported as confirmed vulnerabilities.

## Phase 6 — Stateful Business Logic Assessment

Objectives:
- Model multi-step API workflows.
- Track application state between requests.
- Test transaction and account workflows.
- Identify workflow authorisation weaknesses.
- Detect invalid state transitions where testable.

Deliverables:
- Workflow execution framework.
- State-aware test cases.
- Business logic detection rules.
- Workflow evidence.

Exit criteria:
- Multi-step workflows execute correctly.
- Findings demonstrate actual violations of defined security expectations.

## Phase 7 — Evidence and Risk Engine

Objectives:
- Standardise security findings.
- Store request and response evidence safely.
- Classify finding confidence.
- Calculate risk scores.
- Avoid duplicate findings.

Deliverables:
- Finding data model.
- Evidence storage.
- Risk assessment engine.
- Finding deduplication.

Exit criteria:
- Findings can be reproduced.
- Risk scores have documented reasoning.
- Sensitive information is redacted.

## Phase 8 — Frontend Dashboard

Objectives:
- Build a React and TypeScript interface.
- Display registered targets.
- Configure assessments.
- Show scan progress.
- Display findings and evidence.
- Provide risk summaries.

Deliverables:
- Dashboard.
- Target management interface.
- Scan configuration.
- Findings interface.
- Evidence viewer.

Exit criteria:
- Frontend communicates with the backend.
- Users can manage and inspect actual assessments.

## Phase 9 — Reporting and Regression Testing

Objectives:
- Generate security assessment reports.
- Retest previously discovered vulnerabilities.
- Compare results across scans.
- Track remediation status.
- Detect recurring issues.

Deliverables:
- Report generation.
- Regression test framework.
- Scan comparison.
- Remediation tracking.

Exit criteria:
- Patched endpoints can be retested.
- Historical scan results remain available.
- Reports reflect actual assessment data.

## Phase 10 — Evaluation and Deployment

Objectives:
- Test against vulnerable and patched SecureBank endpoints.
- Evaluate detection accuracy.
- Measure false positives and false negatives.
- Test external authorised APIs.
- Compare selected checks against established security testing tools.
- Containerise the applications.

Deliverables:
- Evaluation report.
- Reproducible test scenarios.
- Docker configuration.
- Installation documentation.
- Demonstration workflow.

Exit criteria:
- Core features work reliably.
- Evaluation results are documented honestly.
- A new developer can reproduce the environment.

---

## Development Rules

1. Implement features incrementally.
2. Write automated tests alongside functionality.
3. Never fabricate findings or test results.
4. Document limitations and false positives.
5. Use genuine Git commits.
6. Never test systems without authorisation.
7. Do not expose credentials or sensitive evidence.
8. Do not claim production readiness without appropriate validation.