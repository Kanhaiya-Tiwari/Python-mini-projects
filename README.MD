

# ☸️ Project: Kubernetes Pod Checker (DevOps Style)

## 🎯 **Goal**

Build a Python script that:

✔ Queries Kubernetes cluster
✔ Detects unhealthy pods
✔ Logs issues
✔ Optionally auto-recovers
✔ Handles command failures

---

# 🧠 **What Problem Does This Solve?**

In real clusters:

❌ Pods crash
❌ Pods stuck in `CrashLoopBackOff`
❌ Pods `Pending` forever
❌ Manual checking = nightmare

Automation script helps:

✅ Fast detection
✅ Incident response
✅ Self-healing workflows

---

# 🔧 **Why Use `subprocess` Instead of Kubernetes SDK?**

Because:

✔ Beginners already know kubectl
✔ Faster to prototype
✔ No auth complexity

Real-world teams use:

👉 Kubernetes Python Client (later)

---

# 🚨 **Limitations of Your Basic Script**

❌ Just prints output
❌ No parsing
❌ No error handling
❌ No namespace support
❌ No detection logic


## ✅ 1️⃣ Calls Kubernetes

Equivalent to:

```bash
kubectl get pods -n default
```

---

## ✅ 2️⃣ Parses Output

Extracts:

✔ Pod name
✔ Pod status

Example raw line:

```
nginx-7d8f9d6c4b-abcde   1/1   Running   0   2d
```

---

## ✅ 3️⃣ Detects Problems

Flags pods NOT:

✔ Running
✔ Completed

Detects:

❌ CrashLoopBackOff
❌ Error
❌ Pending
❌ ImagePullBackOff

---

## ✅ 4️⃣ Logs Incidents

Example log:

```
WARNING - Unhealthy Pod: payment-api (CrashLoopBackOff)
```

---

# 🖥 **Example Output**

```
frontend-pod → Running
payment-api → CrashLoopBackOff
```

---

# 🚀 **Real DevOps Extensions**

---

## 🔁 **1️⃣ Auto-Delete Bad Pods**

```python
kubectl delete pod <pod>
```

Used for stateless workloads.

---

## ❤️ **2️⃣ Restart Deployment**

```bash
kubectl rollout restart deployment myapp
```

---

## 🚨 **3️⃣ Alerting System**

Slack / Email if pod unhealthy.

---

## 📊 **4️⃣ Multi-Namespace Monitoring**

Loop across namespaces:

```bash
kubectl get ns
```

---

## ⏱ **5️⃣ Continuous Monitoring Loop**

Run every X seconds.

---

## ☸️ **6️⃣ Kubernetes Python Client (Advanced)**

Cleaner approach:

```bash
pip install kubernetes
```

---

# 🎯 **Interview Value**

Weak answer:

❌ “I ran kubectl using Python.”

Strong answer:

✅ “I built a Kubernetes pod health checker.”
✅ “Detects CrashLoopBackOff & Pending pods.”
✅ “Logs cluster incidents.”
✅ “Designed for auto-healing extension.”

💥 That’s real DevOps talk.

---

# 🚨 Brutal Upgrade Challenge

If you want resume-worthy project:

✔ Detect unhealthy pods
✔ Restart deployment automatically
✔ Alert team
✔ Dockerize script
✔ Add dashboard
