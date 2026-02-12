FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# This container needs AWS credentials to talk to your AWS account.
# When running, either:
#  - Mount your ~/.aws folder:
#    docker run --rm -v ~/.aws:/root/.aws aws-ec2-inventory
#  - OR pass env vars: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_DEFAULT_REGION

CMD ["python", "main.py"]
