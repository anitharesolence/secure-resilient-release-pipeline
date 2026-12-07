# Rollback Procedure

## Objective

Restore the last successfully deployed application version if a new release fails.

## Known-good release

The following commit SHA has successfully passed the quality checks, build, publishing and deployment stages:

`addd1e045e87df9c3821ecf4ddede399d699221b`

## Recovery commands

### 1. Pull the known-good image

```bash
docker pull ghcr.io/anitharesolence/production-web-api:addd1e045e87df9c3821ecf4ddede399d699221b
```

### 2. Remove the failed container

```bash
docker rm -f production-web-api
```

### 3. Deploy the known-good version

```bash
docker run -d --name production-web-api \
  -p 8000:8000 \
  ghcr.io/anitharesolence/production-web-api:addd1e045e87df9c3821ecf4ddede399d699221b
```

### 4. Verify recovery

```bash
docker ps
docker logs production-web-api
curl --fail http://localhost:8000/health
curl --fail "http://localhost:8000/add?a=10&b=20"
```

Expected responses:

```json
{"status":"ok"}
{"result":30}
```

Wait until the application is ready before executing the smoke tests.

## Recovery policy

- Use the last successfully deployed image.
- Use commit SHA tags instead of the latest tag.
- Do not rebuild the previous release.
- Verify application health after rollback.
- Authenticate to GHCR if the package is private.

## Environment and validation

The automated test deployment uses a temporary GitHub-hosted runner. The above commands describe recovery on a Docker host.

The known-good release has passed automated deployment and smoke tests. An actual rollback execution has not been performed.