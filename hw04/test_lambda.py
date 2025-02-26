import boto3

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table("hw04-RYV20001")

bucket_name = "hw04-ryv20001"
test_name = "test_file.txt"

def test_s3_upload_triggers_lambda():
    s3.put_object(Bucket = bucket_name, Key = test_name, Body="Test data")
    response = table.scan()
    items = response.get("Items", [])
    for item in items:
        if item["file_name"] == test_name:
            test = item
    assert test
    assert "upload_date" in test
    assert "file_size" in test
    assert "e_tag" in test
