'''
runs test for the file s3_buckets.py
'''
import os
from unittest.mock import patch
import boto3
from moto import mock_s3
from s3_buckets import list_buckets, upload, list_contents, delete_objects

@mock_s3
def test_list_buckets(capsys):
    '''
    Tests list buckets by creating a bucket and uses capsys to
    capture the output printed. This is then used to assert 
    whether it exist.
    '''
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket = "TEST")
    list_buckets()
    captured = capsys.readouterr()
    assert "TEST" in captured.out

@mock_s3
def test_upload():
    '''
    Creates a test bucket along with a test folder. It then uses patch 
    so that the user doesn't have to input a number and it is automatically 
    done. Then checks if the file was added to the bucket.
    '''
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket = "TEST")
    test_folder = "folder"
    os.makedirs(test_folder, exist_ok=True)
    test_file_path = os.path.join(test_folder, "file.txt")
    with open(test_file_path, "w", encoding="utf-8") as file:
        file.write("random words for something in file")
    with patch('builtins.input', return_value = '0'):
        upload(test_folder, "TEST")
    content = s3.list_objects_v2(Bucket = "TEST")
    assert 'Contents' in content
    assert any(object['Key'] == "file.txt" for object in content['Contents'])

@mock_s3
def test_list_contents():
    '''
    Creates a bucket and puts an object or file, file.txt to the bucket.
    It then makes sure that the file.txt is in the bucket. 
    '''
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket = "TEST")
    s3.put_object(Body="Testing the file", Bucket = "TEST", Key = "file.txt")
    with patch('builtins.print') as obj:
        list_contents("TEST")
        obj.assert_any_call('file.txt')

@mock_s3
def test_delete_objects():
    '''
    Creates a bucket and then adds an object to the bucket. 
    It will then delete the object from the bucket and check to 
    make sure that the file added is not there. 
    '''
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket = "TEST")
    s3.put_object(Body = "Testing the file", Bucket="TEST", Key = "file.txt")
    delete_objects("TEST", "file.txt")
    deleted = s3.list_objects_v2(Bucket="TEST")
    assert 'Contents' not in deleted
