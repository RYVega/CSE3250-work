import json
import boto3

s3 = boto3.client('s3')

def add_object(event, context):
    path = event.get("pathParameters", {})
    buckets = path.get("bucket-name")
    body = json.loads(event.get("body", "{}"))
    object_name = body.get("object-name")
    file_content = body.get("file-content")
    s3.put_object(Bucket=buckets, Key=object_name, Body=file_content)
    return {
        'statusCode': 200,
        'body': json.dumps('added object!')
    }
