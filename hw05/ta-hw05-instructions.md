To test this assignment make sure to have aws credentials in and have all dependencies downloaded like boto3. After that you should be able to test the file test_functions.py by doing python -m pytest test_functions.py. You should also be able to edit my lambda functions here and when making pull requests it should update the lambda function.

The S3 bucket that I used to test the API is hw05-test-bucket0

Small issue that was resolved: At times the pytest wouldn't work even though it should have. I changed the configuration of the list_buckets function to have a increased timeout of 10sec and it was resolved. 