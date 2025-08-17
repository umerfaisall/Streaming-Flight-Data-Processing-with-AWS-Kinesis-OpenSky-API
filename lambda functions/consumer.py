import boto3
import json
import os
import base64

# Initialize DynamoDB client
dynamodb = boto3.resource("dynamodb", region_name=os.environ.get("AWS_REGION", "us-east-1"))
table = dynamodb.Table(os.environ["DYNAMODB_TABLE"])  # pass table name as env var

def lambda_handler(event, context):
    for record in event["Records"]:
        # Decode Kinesis payload
        payload = json.loads(base64.b64decode(record["kinesis"]["data"]).decode("utf-8"))

        # Write to DynamoDB
        table.put_item(Item={
                "icao24": payload["icao24"],  # Partition key
                "time_position": str(payload.get("time_position", "0")),  # Sort key (as string)
                "callsign": payload.get("callsign"),
                "origin_country": payload.get("origin_country"),
                "lat": str(payload.get("lat")),
                "lon": str(payload.get("lon")),
                "altitude": str(payload.get("altitude")),
                "velocity": str(payload.get("velocity"))
            })

        print("Stored:", payload["icao24"])
    return {"statusCode": 200}
