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
