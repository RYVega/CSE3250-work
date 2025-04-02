import json
import boto3
from PIL import Image
import io
from urllib.parse import unquote_plus

s3 = boto3.client('s3')

def create_thumbnail(event, context):
    print("Event:", json.dumps(event))
    for record in event['Records']:
        sns_message = json.loads(record['body'])
        sns_body = json.loads(sns_message['Message'])

        upload_event = sns_body['Records'][0]
        upload_bucket = upload_event['s3']['bucket']['name']
        object_key = unquote_plus(upload_event['s3']['object']['key'])

        image_response = s3.get_object(Bucket=upload_bucket, Key=(object_key))
        image_content = image_response['Body'].read()

        image = Image.open(io.BytesIO(image_content))
        image.thumbnail((128, 128))

        resize = io.BytesIO()
        image.save(resize, format=image.format)
        resize.seek(0)

        #new_key = f"{object_key}_thumbnail"
        s3.put_object(Bucket='hw07-ryv20001-thumbnail', Key=object_key, Body=resize)
    
    return {
        'statusCode': 200,
        'body': json.dumps('Thumbnail made, yay!')
    } 
