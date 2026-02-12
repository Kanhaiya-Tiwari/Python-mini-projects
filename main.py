import boto3
import logging

logging.basicConfig(level=logging.INFO)

ec2 = boto3.client("ec2")


def list_instances():
    try:
        response = ec2.describe_instances()

        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:

                instance_id = instance["InstanceId"]
                state = instance["State"]["Name"]
                instance_type = instance["InstanceType"]
                public_ip = instance.get("PublicIpAddress", "N/A")

                print("-----------------------------------")
                print(f"Instance ID : {instance_id}")
                print(f"State       : {state}")
                print(f"Type        : {instance_type}")
                print(f"Public IP   : {public_ip}")

    except Exception as e:
        logging.error(f"AWS Error: {str(e)}")


if __name__ == "__main__":
    list_instances()