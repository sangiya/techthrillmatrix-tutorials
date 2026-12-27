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
