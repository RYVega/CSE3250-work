import json
import boto3

s3 = boto3.client('s3')

def delete_object(event, context):
    path = event.get("pathParameters", {})
    buckets = path.get("bucket-name")
    body = json.loads(event.get("body", "{}"))
    object_name = body.get("object-name")
    s3.delete_object(Bucket=buckets, Key=object_name)
    return {
        'statusCode': 200,
        'body': json.dumps('deleted object!')
    } 