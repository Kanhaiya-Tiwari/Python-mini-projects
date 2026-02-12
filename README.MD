
Explain Project 3: Docker Automation.

---

Good. This is **real DevOps territory**. But your current script is extremely naive.


```python
subprocess.run(["docker", "ps"])
subprocess.run(["docker", "restart", "nginx"])
```

# 🐳 Project: Docker Automation (DevOps Style)

## 🎯 **Goal**

Build a Python script that:

✔ Interacts with Docker via CLI
✔ Lists containers
✔ Restarts unhealthy containers
✔ Handles failures
✔ Logs actions
✔ Can be scheduled / daemonized

---

# 🧠 **What Problem Does This Solve?**

In real infrastructure:

❌ Containers crash
❌ Services freeze
❌ Manual restart = slow + error-prone

Automation script can:

✅ Detect issues
✅ Restart containers
✅ Reduce downtime

---

# 🔧 **Why Use `subprocess`?**

Python does **not control Docker directly** (unless using Docker SDK).

`subprocess` allows Python to run:

✔ docker
✔ kubectl
✔ terraform
✔ ansible

👉 It bridges Python ↔ System Commands

---

# 🚨 **Problems With Your Basic Script**

❌ No error checking
❌ No output capture
❌ No logging
❌ Assumes container exists
❌ No validation



# 🔍 **What This Version Does Better**

---

## ✅ 1️⃣ Captures Output

```python
capture_output=True
```

👉 You can analyze results

---

## ✅ 2️⃣ Handles Errors

```python
check=True
```

👉 Prevents silent failures

---

## ✅ 3️⃣ Logs Everything

Example log:

```
INFO - Restarting container: nginx
ERROR - Command failed: docker restart nginx
```

👉 Critical for debugging

---

# 🚀 **Real DevOps Extensions**

---

## 🔎 **1️⃣ Restart Only If Container Exists**

```python
docker inspect nginx
```

---

## ❤️ **2️⃣ Health Check + Restart**

```python
docker inspect --format='{{.State.Health.Status}}' nginx
```

Python checks:

✔ healthy → ignore
✔ unhealthy → restart

---

## 🔁 **3️⃣ Auto-Healing Script**

Logic:

```
Check container health
If unhealthy → restart
If restart fails → alert
```

---

## 📢 **4️⃣ Slack Alert on Failure**

---

## 🐳 **5️⃣ Docker SDK Alternative (Cleaner)**

Instead of subprocess:

```bash
pip install docker
```

```python
import docker

client = docker.from_env()
containers = client.containers.list()
```

👉 More “Pythonic”, less CLI parsing

---

# 🎯 **Interview Value**

Weak answer:

❌ “I ran docker commands using Python.”

Strong answer:

✅ “I built a Docker automation tool.”
✅ “It validates container state.”
✅ “Handles restart failures.”
✅ “Logs operational events.”
✅ “Designed for auto-healing workflows.”


# 🚨 Brutal Upgrade Challenge


✔ Restart unhealthy containers automatically
✔ Multi-container support
✔ Retry logic
✔ Alerting
✔ Dockerized script
