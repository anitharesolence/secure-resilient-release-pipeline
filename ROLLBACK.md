
# Deployment Recovery and Rollback Plan

## 1. Objective

Restore application availability when a deployment fails and verify that the application is functioning correctly after recovery.

## 2. Recovery Triggers

Initiate recovery when:

- The application container fails to start.
- Application health checks fail.
- Functional smoke tests fail.
- The application becomes unavailable after deployment.

## 3. Recovery Strategy

Docker images are stored in GitHub Container Registry (GHCR) and tagged using the Git commit SHA.

The pipeline demonstrates deployment recovery by restoring a known-good Docker image after a simulated container failure.

## 4. Automated Recovery Process

The GitHub Actions workflow performs the following steps:

1. Pull and deploy the published Docker image.
2. Verify application health and functionality.
3. Remove the running container.
4. Simulate a failed deployment.
5. Confirm that the failed container exits with code 1.
6. Remove the failed container.
7. Redeploy the known-good image.
8. Execute health and functional smoke tests.
9. Generate recovery evidence.

## 5. Manual Rollback Procedure

Identify a previously verified image using its Git commit SHA.

Set the image name:

```bash
IMAGE=ghcr.io/anitharesolence/secure-resilient-release-pipeline:<known-good-commit-sha>
```

Authenticate to GHCR if required.

Pull the known-good image:

```bash
docker pull "$IMAGE"
```

Remove the failed container:

```bash
docker rm -f production-web-api
```

Deploy the known-good image:

```bash
docker run -d \
  --name production-web-api \
  --memory 256m \
  --cpus 0.5 \
  --cap-drop ALL \
  --security-opt no-new-privileges \
  -p 127.0.0.1:8000:8000 \
  "$IMAGE"
```

## 6. Recovery Validation

Check container status:

```bash
docker ps
```

Check application logs:

```bash
docker logs production-web-api
```

Verify application health:

```bash
curl --fail --retry 10 \
  --retry-all-errors --retry-delay 3 \
  http://localhost:8000/health
```

Expected response:

```json
{"status":"ok"}
```

Verify application functionality:

```bash
curl --fail "http://localhost:8000/add?a=10&b=20"
```

Expected response:

```json
{"result":30}
```

## 7. Recovery Success Criteria

- Container is running.
- Health endpoint returns HTTP 200.
- Functional endpoint returns the expected result.
- Recovery evidence is generated.
- Application availability is restored.

## 8. Recovery Evidence

GitHub Actions generates the following artifact:

deployment-recovery-reports

Files:

- recovery-report.txt
- container-status.txt
- container-logs.txt

Workflow execution history:

https://github.com/anitharesolence/secure-resilient-release-pipeline/actions

## 9. Limitations

- Automated recovery is tested in a temporary GitHub Actions environment.
- The demonstration restores the same known-good image after a simulated deployment failure.
- Manual rollback between different image versions is documented but has not been tested.
- The application is stateless and does not require database restoration.
- Production recovery time and recovery point objectives have not been established.

## 10. Recovery Status

Automated deployment recovery: PASSED

Application health verification: PASSED

Functional smoke tests: PASSED

Manual version rollback: DOCUMENTED, NOT TESTED
