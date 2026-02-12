

# 🚀 Project: Server Health Monitor (DevOps Style)

## 🎯 **Goal**

Build a Python monitoring agent that:

✔ Collects system metrics
✔ Detects abnormal usage
✔ Logs events
✔ Runs continuously
✔ Can be extended for alerts (Slack/Email)

---

# 🧠 **What Problem Does This Solve?**

In real DevOps:

❌ Servers crash due to high CPU
❌ Manual checking is impossible at scale
❌ Need automatic monitoring

This script acts like a **mini monitoring agent** (like Datadog / CloudWatch).

---

# 🔧 **Features We’ll Build**

✅ CPU monitoring
✅ Memory monitoring
✅ Disk monitoring
✅ Threshold alerts
✅ Logging
✅ Continuous loop

---

# 📦 **Requirements**

Install dependencies:

```bash
pip install psutil
```

# 🔍 **What This Script Actually Does**

### ✅ 1️⃣ Collects Metrics

Using:

```python
psutil.cpu_percent()
psutil.virtual_memory()
psutil.disk_usage('/')
```

👉 Reads real system stats

---

### ✅ 2️⃣ Logs Everything

Example log output:

```
2026-02-12 10:00:01 - INFO - CPU: 45% | Memory: 62% | Disk: 71%
2026-02-12 10:00:11 - WARNING - ⚠️ High CPU Usage: 89%
```

👉 Useful for debugging & audits

---

### ✅ 3️⃣ Detects Problems

If thresholds exceeded → WARNING

👉 Mimics monitoring alerts

---

### ✅ 4️⃣ Runs Continuously

```python
while True:
```

👉 Behaves like a daemon / agent

---

# 📁 **Generated Files**

✔ `monitor.log` → activity history

---

# 🔥 **How to Run It**

```bash
python monitor.py
```

Stop with:

```bash
CTRL + C
```

Run in background (Linux/Mac):

```bash
nohup python monitor.py &
```

---

# 🏗 **Real DevOps Extensions (IMPORTANT)**

---

## 📢 **1️⃣ Slack Alert Integration**

```python
import requests

def send_slack_alert(message):
    webhook = "YOUR_SLACK_WEBHOOK"
    payload = {"text": message}
    requests.post(webhook, json=payload)
```

Trigger when CPU high.

## 📧 **2️⃣ Email Alerts**

Use `smtplib`


## 📊 **3️⃣ Push to Monitoring System**

Send metrics to:

✔ Prometheus Pushgateway
✔ REST API
✔ Grafana backend



Build & run:

```bash
docker build -t monitor .
docker run monitor
```

👉 Now it's portable like a real agent

---

# 🎯 **Interview Value**

When asked:

**“Have you used Python in DevOps?”**

You say:

✅ “I built a system monitoring agent using psutil.”
✅ “It tracks CPU, memory, disk.”
✅ “Logs abnormal events.”
✅ “Can integrate with Slack alerts.”

💥 That sounds REAL.

---

#