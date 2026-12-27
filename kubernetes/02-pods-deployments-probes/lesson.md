# Kubernetes: Update an App Without a Break

Run a small shop with three Pods, update it without a break, and go back after a bad update.

## What you will learn

- Write a Deployment with three Pods
- Add a readiness and a liveness probe
- Update the app without a break
- Go back after a bad update

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Docker.DockerDesktop`<br>`winget install -e --id Kubernetes.minikube`<br>`winget install -e --id Kubernetes.kubectl`<br>`minikube start` |
| macOS | `brew install --cask docker-desktop`<br>`brew install minikube kubectl`<br>`minikube start` |
| Ubuntu | `sudo snap install microk8s --classic`<br>`sudo snap alias microk8s.kubectl kubectl` |

Official pages: <https://kubernetes.io/docs/home/> and <https://minikube.sigs.k8s.io/docs/start>

## Theory

- **Pod**: runs one copy of your app.
- **Deployment**: keeps the right number of Pods and changes them step by step.
- **Service**: gives all Pods one address.
- **Readiness probe**: can this Pod get visitors now? If not, nobody is sent to it.
- **Liveness probe**: is it still alive? If not, Kubernetes starts the container again.
- **maxUnavailable: 0, maxSurge: 1**: no old Pod stops before a new one is ready, and there is only one extra Pod.
- **ImagePullBackOff**: Kubernetes cannot download the image.

On Ubuntu with MicroK8s, write `sudo` before `kubectl`.

## Code

`shop.yaml`

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shop
spec:
  replicas: 3
  selector:
    matchLabels: {app: shop}
  strategy:
    rollingUpdate: {maxUnavailable: 0, maxSurge: 1}
  template:
    metadata:
      labels: {app: shop}
    spec:
      containers:
        - name: web
          image: nginx:1.28
          ports: [{containerPort: 80}]
          readinessProbe:
            httpGet: {path: /, port: 80}
            periodSeconds: 2
          livenessProbe:
            httpGet: {path: /, port: 80}
            periodSeconds: 10
          resources:
            requests: {cpu: 50m, memory: 32Mi}
            limits: {memory: 128Mi}
```

The Deployment.

`service.yaml`

```yaml
apiVersion: v1
kind: Service
metadata:
  name: shop
spec:
  selector: {app: shop}
  ports: [{port: 80}]
```

The Service.

`test.sh`

```bash
#!/usr/bin/env bash
# Run with a running cluster: bash test.sh
cd "$(dirname "$0")"

check() {
  if [ "$2" = "$3" ]; then echo "$1: OK"; else echo "$1: WRONG"; fi
}
get() { kubectl get deployment shop -o jsonpath="{$1}"; }

kubectl apply -f shop.yaml > /dev/null
kubectl rollout status deploy/shop --timeout=1m > /dev/null
check "3 Pods are ready" "$(get .status.readyReplicas)" 3

kubectl set image deployment/shop web=nginx:9.99 > /dev/null
sleep 5
check "bad update, still 3" "$(get .status.readyReplicas)" 3

kubectl rollout undo deployment/shop > /dev/null
kubectl rollout status deploy/shop --timeout=1m > /dev/null
image=$(get .spec.template.spec.containers[0].image)
check "old image is back" "$image" nginx:1.28
```

Three checks. You need a running cluster. (We ran the commands of this lesson with Kubernetes 1.34 and a simulated machine, KWOK. Names and times on your computer are different.)

## Run it

```text
# All commands of the video, in order. Type them one by one.
kubectl apply -f shop.yaml -f service.yaml
kubectl get pods

# delete one Pod: Kubernetes makes a new one
kubectl delete pod --field-selector metadata.name=YOUR-POD-NAME
kubectl get pods

# open the shop: http://localhost:8080
kubectl port-forward service/shop 8080:80

# a good update
kubectl set image deployment/shop web=nginx:1.29
kubectl rollout status deployment/shop

# a bad update, and back
kubectl set image deployment/shop web=nginx:9.99
kubectl get pods
kubectl rollout undo deployment/shop

# answers
kubectl scale deployment/shop --replicas=5
kubectl get deployment shop
kubectl delete -f shop.yaml -f service.yaml
```

## Test it

```text
bash test.sh
3 Pods are ready: OK
bad update, still 3: OK
old image is back: OK
```

## Common mistakes

- The tag `latest`: you do not know which version runs, and you cannot go back. Write a fixed version.
- The database in the liveness probe: when it is slow, all Pods start again. Liveness checks only the app itself.
- No readiness probe: visitors come to a Pod that is not ready.

## Practice

1. Run five Pods.
2. Open the shop in your browser.
3. Delete everything.

## Solutions

1. `kubectl scale deployment/shop --replicas=5`

2. `kubectl port-forward service/shop 8080:80`, then open <http://localhost:8080>.

3. `kubectl delete -f shop.yaml -f service.yaml`

## Interview questions

**Readiness or liveness: what is the difference?**
Readiness stops the visitors for a moment. Liveness starts the container again.

**How do you update without a break?**
With a rolling update and a readiness probe. An old Pod stops only when a new one is ready.

**How do you undo an update?**
`kubectl rollout undo deployment/shop`

## Next lesson

Spring Boot: save data safely.
