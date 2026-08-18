import json
import boto3

def lambda_handler(event, context):
   volume_id = event["resources"][0].split("/")[1]
   ec2 = boto3.client('ec2', region_name="us-east-1")

   vol = ec2.describe_volumes(VolumeIds=[volume_id])["Volumes"][0]

   if vol["VolumeType"] in ("io1","io2") and vol["State"] == "available":
       ec2.delete_volume(VolumeId=volume_id)

       print(f"Deleted {volume_id} successfully!")
