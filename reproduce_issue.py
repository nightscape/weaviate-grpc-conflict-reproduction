#!/usr/bin/env python3
"""
Minimal reproduction of weaviate-client gRPC proto conflict.

This demonstrates the conflict between weaviate-client (>=4.15.0) 
and grpcio-health-checking due to duplicate proto symbol registration.
"""

print("Attempting to import both weaviate and grpcio-health-checking...")
print("-" * 60)

try:
    # This import works fine
    print("1. Importing weaviate...")
    import weaviate
    print("   ✓ weaviate imported successfully")
    
    # This import causes the duplicate symbol error
    print("2. Importing grpc_health.v1...")
    from grpc_health.v1 import health_pb2
    print("   ✓ grpc_health.v1 imported successfully")
    
    print("-" * 60)
    print("SUCCESS: No conflict detected!")
    
except TypeError as e:
    print(f"   ✗ ERROR: {e}")
    print("-" * 60)
    print("FAILED: Proto conflict detected!")
    print("\nThis error occurs because weaviate-client bundles its own")
    print("grpc.health.v1 proto definitions that conflict with the")
    print("standard grpcio-health-checking package.")
    exit(1)