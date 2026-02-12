FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# To allow this container to control Docker on your host,
# run it with the Docker socket mounted, for example:
# docker run -v /var/run/docker.sock:/var/run/docker.sock docker-automation

CMD ["python", "main.py"]
