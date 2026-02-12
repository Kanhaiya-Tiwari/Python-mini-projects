**Corrected sentence:**
Explain Project 2: Website Uptime Checker in detail.

---

Good. This project is **very close to real DevOps monitoring**. Let’s evolve your basic loop into something **production-grade**, not just “UP/DOWN printing.”

---

# 🌐 Project: Website Uptime Checker (DevOps Style)

## 🎯 **Goal**

Build a Python script that:

✔ Checks if a website/API is reachable
✔ Detects downtime
✔ Logs results
✔ Handles errors (timeouts, DNS failure)
✔ Runs continuously
✔ Can trigger alerts

---

# 🧠 **What Problem Does This Solve?**

In real systems:

❌ Websites go down
❌ APIs stop responding
❌ SSL expires
❌ Slow response hurts UX

DevOps teams need:

✅ Continuous uptime checks
✅ Fast failure detection
✅ Alerts

This script mimics **Pingdom / UptimeRobot / StatusCake**.

---

# 🚨 **Problems With Your Basic Script**

Your version works but:

❌ No timeout handling
❌ Crashes on network error
❌ No logs
❌ No response time tracking
❌ No alerting

Let’s fix that.

# 🔍 **What This Version Does Better**

## ✅ 1️⃣ Timeout Protection

```python
requests.get(URL, timeout=5)
```

👉 Prevents script hanging forever

---

## ✅ 2️⃣ Measures Response Time

```python
response_time = time.time() - start_time
```

👉 Detects slow systems (performance monitoring)

---

## ✅ 3️⃣ Proper Logging

Example log:

```
2026-02-12 10:00:01 - INFO - ✅ UP | Status: 200 | Response: 0.45s
2026-02-12 10:01:01 - ERROR - ⏳ TIMEOUT – Website too slow
```

👉 Useful for SLA tracking

---

## ✅ 4️⃣ Error Handling

Handles:

✔ Timeout
✔ DNS failure
✔ No internet
✔ Unexpected crash

👉 Real production necessity

---

# 📁 **Generated File**

✔ `uptime.log`

---

# 🔥 **How DevOps Teams Extend This**

---

## 📢 **1️⃣ Slack / Teams Alert**

```python
def send_alert(message):
    requests.post(WEBHOOK_URL, json={"text": message})
```

Trigger when DOWN.

---

---

## 📧 **2️⃣ Email Alert**

Send downtime notifications.

---

---

## 📊 **3️⃣ Store Metrics**

Push to:

✔ Prometheus
✔ Grafana
✔ CloudWatch

---

---

## 🔁 **4️⃣ Multi-URL Monitoring**

```python
urls = ["https://site1.com", "https://api.site2.com"]

for url in urls:
    check(url)
```

👉 Realistic scenario

---

---

## 🐳 **5️⃣ Dockerize It**

**Dockerfile**

```dockerfile
FROM python:3.11
WORKDIR /app
COPY . .
RUN pip install requests
CMD ["python", "uptime.py"]
```

---

# 🎯 **Interview Value**

When asked:

**“How have you used Python in DevOps?”**

Strong answer:

✅ “I built an uptime monitoring tool.”
✅ “Tracks response codes & latency.”
✅ “Handles timeouts & connection failures.”
✅ “Logs incidents.”
✅ “Can trigger alerts.”

💥 Now you sound like an engineer, not a student.

---

# 🚨 Brutal Upgrade Challenge (If You’re Serious)

Add:

✔ Retry logic
✔ Alert only after X failures
✔ Dashboard UI
✔ Historical stats
✔ Parallel checks (threading)

