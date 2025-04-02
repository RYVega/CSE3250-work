import json
import boto3
import os

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('hw07-ryv20001-metadata')

def metadata_handler(event, context):

    for x in event['Records']:
        try:
            sqs_body = json.loads(x['body'])
            sns_message = json.loads(sqs_body['Message'])

            bucket = sns_message['Records'][0]['s3']['bucket']['name']
            key = sns_message['Records'][0]['s3']['object']['key']
            file_size = sns_message['Records'][0]['s3']['object']['size']
            time = sns_message['Records'][0]['eventTime']

            table.put_item(
                Item = {
                    'file_name':key,
                    "bucket": bucket,
                    'upload_date':time,
                    'file_size':file_size,
                    'last_modified':time
                    }
                )
            print("Successfully entered in DynamoDB") 
        except Exception as e:
            print(e)
    return {
        'statusCode': 200,
        'body': json.dumps('files processed')
    }