import pytest
import requests
import base64
import time 

def test_list_buckets():
    response = requests.get('https://3w7a5wydv0.execute-api.us-east-1.amazonaws.com/dev/list')
    time.sleep(2)
    assert 'buckets' in response.json()

def test_list_objects():
    response = requests.get('https://3w7a5wydv0.execute-api.us-east-1.amazonaws.com/dev/hw05-test-bucket0')
    assert 'objects' in response.json()

def test_add_object():
    body = 'test'
    encoded = base64.b64encode(body.encode()).decode()
    file = {'object-name': 'test.txt', 'file-content': encoded}
    response = requests.post('https://3w7a5wydv0.execute-api.us-east-1.amazonaws.com/dev/hw05-test-bucket0', json = file)
    assert response.text == '"added object!"'

def test_delete_object():
    file = {'object-name': 'test.txt'}
    response = requests.delete('https://3w7a5wydv0.execute-api.us-east-1.amazonaws.com/dev/hw05-test-bucket0/test.txt', json = file)
    assert response.text == '"deleted object!"'