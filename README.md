# Kubernetes HPA Autoscaler

Flask application with Prometheus metrics, Horizontal Pod Autoscaler (CPU/memory), optional custom metrics via Prometheus Adapter, and Locust load tests.

## Architecture

```text
Ingress (TLS) -> Service -> Deployment (2-10 pods)
                              ^
                              | HPA (CPU 60%, Memory 70%)
Prometheus <- ServiceMonitor <- /metrics
Locust load-test -> /load (CPU burn)
```

## HPA behavior

- **minReplicas**: 2 — high availability baseline
- **maxReplicas**: 10 — cost cap under load
- **CPU target**: 60% — scale out when average CPU exceeds threshold
- **Memory target**: 70% — catch memory-bound workloads

Custom metrics HPA (`prometheus/custom-metrics.yml`) scales on `http_requests_per_second` when Prometheus Adapter is installed.

## Quick start

```bash
make deploy
kubectl get hpa -w
make load-test
make monitor
```

## License

MIT
