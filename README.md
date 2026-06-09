# Understanding Kubernetes ConfigMaps and Secrets

This repository demonstrates how to use **ConfigMaps** and **Secrets** in Kubernetes to manage application configuration and sensitive data separately from application code.

## Project Overview

In Kubernetes, applications often require:

* Configuration values (application settings, URLs, environment names, etc.)
* Sensitive information (passwords, API keys, tokens, credentials)

Kubernetes provides:

* **ConfigMaps** for non-sensitive configuration data
* **Secrets** for sensitive information

This project contains examples showing how both can be used within Kubernetes deployments.

---

## Repository Structure

```text
understading-k8s-configmap-and-secrets/
│
├── deployment.yaml
├── configmap.yaml
├── secret.yaml
├── service.yaml
└── README.md
```

The exact files may vary between branches depending on the demonstration.

---

## Branches

This repository contains **two branches**, each focusing on a different approach.

### 1. Main Branch

The `main` branch demonstrates the use of:

* Kubernetes ConfigMaps
* Kubernetes Secrets
* Environment variable injection
* Application deployment using Kubernetes manifests

Use this branch to understand the basic concepts and implementation.

---

### 2. Volume-Mount Branch

The second branch demonstrates how to use:

* ConfigMaps as mounted files
* Secrets as mounted files
* Volume mounts inside containers
* Reading configuration directly from files

This approach is commonly used when applications expect configuration files rather than environment variables.

Switch to the branch using:

```bash
git checkout <branch-name>
```

View all available branches:

```bash
git branch -a
```

---

## What is a ConfigMap?

A ConfigMap stores non-sensitive configuration data in key-value format.

Example use cases:

* Application environment
* Service URLs
* Feature flags
* Application settings

Example:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  APP_ENV: production
  APP_NAME: demo-app
```

---

## What is a Secret?

A Secret stores sensitive information such as:

* Database passwords
* API keys
* Authentication tokens
* Credentials

Example:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: app-secret
type: Opaque
data:
  DB_PASSWORD: <base64-encoded-value>
```

> Note: Secret values are Base64 encoded and should not be considered encrypted by default.

---

## Deploying the Resources

Apply ConfigMap:

```bash
kubectl apply -f configmap.yaml
```

Apply Secret:

```bash
kubectl apply -f secret.yaml
```

Deploy the application:

```bash
kubectl apply -f deployment.yaml
```

Create the service:

```bash
kubectl apply -f service.yaml
```

Verify resources:

```bash
kubectl get configmaps
kubectl get secrets
kubectl get pods
kubectl get svc
```

---

## Verifying Environment Variables

Access the running pod:

```bash
kubectl exec -it <pod-name> -- sh
```

Check environment variables:

```bash
env
```

You should see values injected from ConfigMaps and Secrets.

---

## Learning Outcomes

After completing this project, you will understand:

* Why ConfigMaps are used
* Why Secrets are used
* Difference between ConfigMaps and Secrets
* Environment variable injection
* Volume mounting approach
* Kubernetes configuration management best practices

---

## ConfigMap vs Secret

| Feature               | ConfigMap            | Secret              |
| --------------------- | -------------------- | ------------------- |
| Purpose               | Non-sensitive data   | Sensitive data      |
| Storage Format        | Plain text           | Base64 encoded      |
| Typical Usage         | Application settings | Passwords, API keys |
| Environment Variables | Supported            | Supported           |
| Volume Mounts         | Supported            | Supported           |

---

## Key Takeaways

* Do not hardcode configuration values in application code.
* Use ConfigMaps for application configuration.
* Use Secrets for sensitive information.
* Separate configuration from application logic.
* Kubernetes provides multiple ways to expose configuration to applications.

---

## Author

**Venkata Viswas Tumbali**

This repository was created as part of learning Kubernetes configuration management using ConfigMaps and Secrets.
