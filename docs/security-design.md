
# API Sentinel — Security Design

## 1. Security Philosophy

API Sentinel must itself follow secure engineering practices.

A security testing product should not introduce unnecessary risks to its users, target applications or collected evidence.

All testing must be explicitly authorised and controlled.

## 2. Application Separation

API Sentinel and SecureBank Lab are independent applications.

API Sentinel:
- Manages assessment configurations.
- Executes HTTP requests.
- Analyses responses.
- Stores assessment evidence.

SecureBank Lab:
- Manages users and banking data.
- Processes authentication and authorisation.
- Maintains application state.
- Exposes API endpoints for assessment.

The scanner must interact with SecureBank through HTTP rather than directly querying its database to determine vulnerabilities.

## 3. Authentication Security

Planned controls:
- Password hashing using an established password-hashing algorithm.
- Secure token generation and validation.
- Token expiration.
- Credential redaction.
- No plaintext password storage.
- Separation of test identities.

## 4. Authorisation Security

SecureBank must enforce permissions on the server side.

Security testing will examine:
- Whether users can access another user's objects.
- Whether users can execute functions outside their permissions.
- Whether role restrictions are correctly enforced.
- Whether workflow operations respect ownership and state.

## 5. Scanner Safety

The scanner must implement:
- Explicit target registration.
- Authorised target scope.
- Safe request limits.
- Configurable request timeouts.
- Controlled concurrency.
- Redirect restrictions.
- Response size limits.
- Rate limiting.
- Safe test data.
- No destructive testing by default.

Testing against external APIs requires explicit authorisation.

## 6. Evidence Protection

Assessment evidence may contain sensitive information.

The platform must:
- Redact passwords and tokens.
- Avoid storing unnecessary personal information.
- Restrict access to assessment records.
- Avoid exposing secrets in logs.
- Store only the evidence needed to support findings.
- Protect exported reports.

## 7. Finding Verification

Every security finding must have an evidence-based explanation.

A finding should include:
- Target endpoint.
- HTTP method.
- Assessment identity.
- Test scenario.
- Relevant response evidence.
- Detection rationale.
- Severity.
- Confidence level.
- Reproduction instructions.

Finding classifications:
- Confirmed: Evidence demonstrates the security violation.
- Suspected: Evidence indicates a potential weakness but needs further validation.
- Inconclusive: The assessment could not establish the result.
- Not vulnerable: The tested security expectation was satisfied.

A successful HTTP response alone must not automatically be treated as proof of a vulnerability.

## 8. Business Logic Testing

Business logic tests must use controlled test accounts and fictional data.

Tests should:
- Respect predefined test workflows.
- Avoid irreversible external operations.
- Use isolated test environments.
- Validate application state before and after execution.
- Record reproducible evidence.

## 9. Data Protection

Planned controls:
- Environment-based configuration.
- No committed secrets.
- Password hashing.
- Database access controls.
- Input validation.
- Secure error handling.
- Sensitive-field redaction.
- Appropriate retention of assessment evidence.

## 10. Responsible Use

API Sentinel is designed for authorised security assessments.

Users are responsible for obtaining permission before assessing external systems.

The platform will prioritise non-destructive security testing and clearly document the limitations of its detection capabilities.
