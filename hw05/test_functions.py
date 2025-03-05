import pytest
import requests

def test_list_buckets():
    response = requests.get('https://3w7a5wydv0.execute-api.us-east-1.amazonaws.com/dev/list')
    assert 'buckets' in response.json()

def test_list_objects():
    response = requests.get('https://3w7a5wydv0.execute-api.us-east-1.amazonaws.com/dev/hw05-test-bucket0')
    assert 'objects' in response.json()
