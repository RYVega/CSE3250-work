import boto3
from moto import mock_s3
from S3_buckets import list_buckets, upload, list_contents, delete_objects


@mock_s3
def test_list_buckets(capsys): 
    s3 = boto3.client('s3')
    s3.create_bucket(Bucket="TEST")
    list_buckets()
    captured = capsys.readouterr()
    assert "TEST" in captured.out

#need to add another test