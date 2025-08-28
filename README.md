# Weaviate-Client gRPC Proto Conflict Reproduction

This is a minimal reproduction case for the proto conflict between `weaviate-client` (>=4.15.0) and `grpcio-health-checking`.

## The Issue

Starting from version 4.15.0, weaviate-client bundles its own `grpc.health.v1` proto files which conflicts with the standard `grpcio-health-checking` package, causing:

```
TypeError: Couldn't build proto file into descriptor pool: duplicate symbol 'grpc.health.v1.HealthCheckRequest'
```

## Reproduction Steps

1. Install dependencies:
   ```bash
   uv sync
   ```

2. Run the test script:
   ```bash
   uv run python reproduce_issue.py
   ```

## Expected Result

The script should fail with a TypeError about duplicate proto symbols.

## Workaround

Downgrade to `weaviate-client<=4.14.4` to avoid the conflict.