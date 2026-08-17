import boto3

REGION = "us-east-1"

resource = boto3.client('ec2', region_name=REGION)

vols=resource.describe_volumes().get('Volumes')

for volume in vols:
    volumeid = volume['VolumeId']
    volumetype = volume['VolumeType']

    if volumetype == "io1" or volumetype == "io2":
        resource.delete_volume(VolumeId=volumeid)
    else:
        print(f"you can use Volume ID: {volumeid} and volume type: {volumetype}")
