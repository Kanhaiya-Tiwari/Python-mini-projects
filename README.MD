

# ☁️ Project: AWS EC2 Inventory Script (DevOps Style)

## 🎯 **Goal**

Build a Python script that:

✔ Connects to AWS
✔ Lists EC2 instances
✔ Extracts useful fields
✔ Handles errors
✔ Outputs clean data
✔ Can be reused in automation

---

# 🧠 **What Problem Does This Solve?**

Real DevOps problems:

❌ “How many instances are running?”
❌ “Which instances are stopped?”
❌ “What are their IPs?”
❌ “Audit infrastructure”

This script becomes:

✅ Infra inventory tool
✅ Cost monitoring helper
✅ Ops dashboard backend

---

# 🔧 **Prerequisites**

Install boto3:

```bash
pip install boto3
```

Configure AWS credentials:

```bash
aws configure
```

OR use env variables:

```bash
export AWS_ACCESS_KEY_ID=xxx
export AWS_SECRET_ACCESS_KEY=xxx
export AWS_DEFAULT_REGION=ap-south-1
```

---

# 🚨 **Problem With Raw Output**

`describe_instances()` returns:

```json
{
  "Reservations": [
    {
      "Instances": [
        {
          "InstanceId": "i-12345",
          "State": {"Name": "running"},
          ...
```

👉 You must parse it.


# 🔍 **What This Script Does**

---

## ✅ 1️⃣ Connects to AWS

```python
ec2 = boto3.client("ec2")
```

👉 Uses configured credentials

---

## ✅ 2️⃣ Calls AWS API

```python
describe_instances()
```

👉 Equivalent to AWS CLI:

```bash
aws ec2 describe-instances
```

---

## ✅ 3️⃣ Parses Response

Extracts:

✔ Instance ID
✔ State (running/stopped)
✔ Type
✔ Public IP

👉 Human-readable output

---

# 🖥 **Example Output**

```
Instance ID : i-0abc123
State       : running
Type        : t2.micro
Public IP   : 13.233.xxx.xxx
```

---

# 🚀 **Real DevOps Extensions**

---

## 💰 **1️⃣ Cost Awareness Script**

Filter running instances only:

```python
if state == "running":
```

---

## 🛑 **2️⃣ Stop Idle Instances**

```python
ec2.stop_instances(InstanceIds=[instance_id])
```

👉 Used in cost optimization

---

## 🏷 **3️⃣ Tagging Automation**

```python
ec2.create_tags(
    Resources=[instance_id],
    Tags=[{"Key": "Owner", "Value": "DevOps"}]
)
```

👉 Infra governance

---

## 🚨 **4️⃣ Compliance Check**

Detect:

✔ Un-tagged instances
✔ Wrong instance types
✔ Public exposure

---

## 📊 **5️⃣ Export to CSV**

Useful for audits.

---

# 🎯 **Interview Value**

Weak answer:

❌ “I used boto3.”

Strong answer:

✅ “I built an EC2 inventory automation tool.”
✅ “Parsed AWS API responses.”
✅ “Extracted instance metadata.”
✅ “Can be extended for cost/compliance checks.”

💥 Sounds like real cloud engineering.

# 🚨 Brutal Reality Check

Most learners:

❌ Call describe_instances()
❌ Print raw JSON
❌ Understand nothing

Real engineers:

✔ Parse data
✔ Extract value
✔ Automate decisions
