# Production Web API CI/CD

## Business Objective

Implement an automated CI/CD pipeline for a web API with source control, testing, quality gates, versioned artifact publishing and automated test deployment.

## Technologies Used

- Python and FastAPI
- Git and GitHub
- GitHub Actions
- Pytest and Pytest-cov
- Ruff
- Docker
- GitHub Container Registry (GHCR)

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/health` | Application health check |
| `/add?a=10&b=20` | Addition of two integers |
| `/docs` | Swagger API documentation |

## CI/CD Pipeline

1. Checkout source code.
2. Install dependencies.
3. Perform lint checks.
4. Execute automated tests.
5. Enforce a minimum coverage of 80%.
6. Upload test and coverage reports.
7. Build the Docker image.
8. Publish the commit-SHA-tagged image to GHCR.
9. Deploy to the test environment.
10. Execute smoke tests.
11. Collect deployment logs and clean up.

## Quality Gates

A failed lint check, test or coverage gate prevents the build and subsequent deployment.

Artifact publishing and deployment are executed only on successful pushes to the main branch.

## Docker Best Practices

- Lightweight Python base image.
- Non-root container user.
- Health check configuration.
- Commit-SHA-based image versioning.
- Exclusion of unnecessary files using `.dockerignore`.

## Test Environment

The application is deployed to a temporary GitHub-hosted runner. Smoke tests verify the application before the container is removed.

## Failure and Recovery Validation

- An intentional test failure demonstrated that failed tests block the build.
- The correct assertion was restored and the pipeline passed.
- An initial deployment failed because of a connection reset during application startup.
- The smoke test retry mechanism was improved.
- The subsequent complete pipeline passed successfully.

## Rollback

Refer to [ROLLBACK.md](ROLLBACK.md) for recovery instructions using the last successfully deployed image.

Rollback instructions are documented but an actual rollback has not been executed.

## Repository

https://github.com/anitharesolence/production-web-api