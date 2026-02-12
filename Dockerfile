FROM python:3.11-slim

WORKDIR /app

# Install kubectl for talking to the Kubernetes API via CLI
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl ca-certificates && \
    curl -fsSLo /usr/local/bin/kubectl https://dl.k8s.io/release/$(curl -fsSL https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl && \
    chmod +x /usr/local/bin/kubectl && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# When running, mount your kubeconfig so kubectl can talk to your cluster:
# docker run --rm -v ~/.kube:/root/.kube k8s-pod-checker

CMD ["python", "main.py"]
