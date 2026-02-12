import subprocess
import logging

logging.basicConfig(
    filename="docker_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_command(command):
    """Run shell command safely"""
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


def list_containers():
    logging.info("Listing running containers")
    output = run_command(["docker", "ps"])

    if output:
        print(output)
    else:
        print("Failed to list containers")


def restart_container(container_name):
    logging.info(f"Restarting container: {container_name}")

    output = run_command(["docker", "restart", container_name])

    if output:
        logging.info(f"Container restarted: {container_name}")
        print(f"Restarted {container_name}")
    else:
        print(f"Failed to restart {container_name}")


def main():
    list_containers()
    restart_container("nginx")


if __name__ == "__main__":
    main()
