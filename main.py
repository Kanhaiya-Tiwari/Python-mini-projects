import subprocess
import logging

logging.basicConfig(
    filename="k8s_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_kubectl_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip()

    except subprocess.CalledProcessError as e:
        logging.error(f"Command failed: {' '.join(command)}")
        logging.error(e.stderr.strip())
        return None


def check_pods(namespace="default"):
    logging.info(f"Checking pods in namespace: {namespace}")

    output = run_kubectl_command(
        ["kubectl", "get", "pods", "-n", namespace, "--no-headers"]
    )

    if not output:
        print(" Failed to fetch pods")
        return

    pods = output.split("\n")

    for pod in pods:
        columns = pod.split()
        pod_name = columns[0]
        status = columns[2]

        print(f"{pod_name} → {status}")

        if status not in ["Running", "Completed"]:
            logging.warning(f"⚠️ Unhealthy Pod: {pod_name} ({status})")


if __name__ == "__main__":
    check_pods("default")
