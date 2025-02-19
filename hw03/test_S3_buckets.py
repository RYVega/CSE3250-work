import boto3
from moto import mock_s3
from S3_buckets import list_buckets, upload, list_contents, delete_objects
import os
from unittest.mock import patch

@mock_s3
def test_list_buckets(capsys): 
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket="TEST")
    list_buckets()
    captured = capsys.readouterr()
    assert "TEST" in captured.out

@mock_s3
def test_upload():
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket="TEST")
    testFolder = "folder"
    os.makedirs(testFolder, exist_ok=True)
    test_file_path = os.path.join(testFolder, "file.txt")
    with open(test_file_path, "w") as file:
        file.write("random words for something in file")
    with patch('builtins.input', return_value='0'):
        upload(testFolder, "TEST")
    content = s3.list_objects_v2(Bucket="TEST")
    assert 'Contents' in content
    assert any(object['Key'] == "file.txt" for object in content['Contents'])

@mock_s3
def test_list_contents():
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket="TEST")
    s3.put_object(Body="Testing the file", Bucket="TEST", Key="file.txt")
    with patch('builtins.print') as object:
        list_contents("TEST")
        object.assert_any_call('file.txt')

@mock_s3
def test_delete_objects():
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket="TEST")
    s3.put_object(Body="Testing the file", Bucket="TEST", Key="file.txt")
    delete_objects("TEST", "file.txt")
    deleted = s3.list_objects_v2(Bucket="TEST")
    assert 'Contents' not in deleted