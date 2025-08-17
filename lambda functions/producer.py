import boto3
import urllib.request
import json
import os

# Initialize Kinesis client
kinesis = boto3.client("kinesis", region_name=os.environ.get("AWS_REGION", "us-east-1"))

# OpenSky API endpoint
url = "https://opensky-network.org/api/states/all"

def lambda_handler(event, context):
    try:
        # Fetch data using urllib
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        if "states" in data:
            for flight in data["states"][:50]:  # limit batch size
                record = {
                    "icao24": flight[0],
                    "callsign": flight[1].strip() if flight[1] else None,
                    "origin_country": flight[2],
                    "time_position": flight[3],
                    "lat": flight[5],
                    "lon": flight[6],
                    "altitude": flight[7],
                    "velocity": flight[9]
                }

                kinesis.put_record(
                    StreamName=os.environ["KINESIS_STREAM"],  # pass as env var
                    Data=json.dumps(record).encode("utf-8"),
                    PartitionKey=record["icao24"]
                )
                print("Sent:", record)

        return {"statusCode": 200, "body": "Data sent to Kinesis"}

    except Exception as e:
        print("Error:", str(e))
        return {"statusCode": 500, "body": str(e)}

