# Kubernetes Basics: Keep an App Running

## Why ask for three copies?

Imagine a library website needs three running copies so students can still open it when one stops. Someone must notice the missing copy and replace it. Kubernetes can help manage that work.

## What Kubernetes manages

Kubernetes runs containerized applications on machines in a cluster. You describe how the app should run. Kubernetes tries to make the cluster match that description.

## What is a Pod?

Kubernetes runs containers inside units called Pods. For this lesson, put one copy of the library app in each Pod. Three copies means three Pods.

## A Deployment describes the target

A Deployment can declare that the library app should have three replicas. A replica is another instance of the Pod. The Deployment helps keep the requested number running.

## What happens when one copy stops?

The library app needs three Pods, but only two are running right now. The controller works to restore the desired count. That means one more Pod is needed in this example.

## Why apps use a Service

A replacement Pod can get a new address. Clients should not have to discover every new address. A Kubernetes Service gives clients a stable way to reach the matching Pods.

## Try the count in Python

The practice program compares the desired number of copies with the running number. Enter three for desired and two for running. The result is one. That represents one missing copy.

## Check your understanding

If three copies are requested and three are running, how many are missing? Zero are missing. If only two remain, the controller needs to bring the system back to three.

## Practice

Run the model for three cases: one missing copy, the exact count, and one excess copy. Explain what each result means.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://kubernetes.io/docs/concepts/overview/>
