# Kubernetes: Update an App Without a Break

Run a small shop with three Pods, update it without a break, and go back after a bad update.

- [Study notes, setup, practice and interview questions](./lesson.md)
- [`shop.yaml`](./shop.yaml)
- [`service.yaml`](./service.yaml)
- [`test.sh`](./test.sh)

Run the tests from this folder:

```bash
bash test.sh
```

## Official References

- https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/
