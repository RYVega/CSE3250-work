import json
import boto3

def list_buckets(event, context):
    s3 = boto3.client("s3")
    response = s3.list_buckets()
    buckets = [bucket["Name"] for bucket in response["Buckets"]]
    print("list buckets test")
    return {
        'statusCode': 200,
        'body': json.dumps({"buckets": buckets})
    }
