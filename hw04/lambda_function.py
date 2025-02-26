import json
import boto3

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('hw04-RYV20001')

def lambda_handler(event, context):

    for x in event['Records']:
        try:
            bucket = x['s3']['bucket']['name']
            key = x['s3']['object']['key']
            time = x['eventTime']
            obj = s3.get_object(Bucket=bucket, Key=key)
            file_size = obj['ContentLength']
            e_tag = obj['ETag']
            file_arn = 'arn:aws:s3:::' + bucket + '/' + key

            print('file name: ', key)
            print('upload date: ', time)
            print('file size: ', file_size)
            print('e_tag: ', e_tag)
            print('file arn: ', file_arn)
            print('everything worked')

            table.put_item(
                Item = {
                    'file_name':key,
                    'upload_date':time,
                    'file_size':file_size,
                    'e_tag':e_tag,
                    'file_arn':file_arn
                    }
                )
        except Exception as e:
            print(e)
    return {
        'statusCode': 200,
        'body': json.dumps('files processed')
    }
