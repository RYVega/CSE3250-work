'''
These are methods using the S3 Resource API. Feel free to switch to use
the S3 Client API
'''
import boto3
import os

def create_client():
    '''Create the S3 client'''   
    return boto3.client('s3')

def list_objects(bucket_name):
    '''Returns a list of objects in the bucket'''
    s3 = create_client()
    content = s3.list_objects_v2(Bucket = bucket_name)
    return [obj['Key'] for obj in content.get('Contents', [])]

def upload_file_to_s3(file, bucket_name):
    s3 = create_client()
    local_path = file
    if not os.path.isfile(local_path):
        print(f"The file {file} does not exist.")
        return
    file_name = os.path.basename(local_path)
    s3.upload_file(local_path, bucket_name, file_name)
    print(f"File '{file_name}' uploaded to S3 bucket '{bucket_name}'.")


if __name__ == "__main__":
    bucket_name = "hw06-ryv20001-test"
    print(list_objects(bucket_name))
    folder_path = input("Enter file path").strip('""')
    upload_file_to_s3(folder_path, bucket_name)


