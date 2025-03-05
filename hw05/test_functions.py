import pytest
import requests

def test_list_buckets():
    response = requests.get('https://3w7a5wydv0.execute-api.us-east-1.amazonaws.com/dev/list')
    assert 'buckets' in response.json()
