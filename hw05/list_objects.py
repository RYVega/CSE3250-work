import json
import boto3

s3 = boto3.client('s3')

def list_objects(event, context):
    path = event.get("pathParameters", {})
    buckets = path.get("bucket-name")
    response = s3.list_objects_v2(Bucket=buckets)
    objects = [obj['Key'] for obj in response.get('Contents', [])]
    return {
        'statusCode': 200,
        'body': json.dumps({"bucket": buckets, "objects": objects}),
    }
