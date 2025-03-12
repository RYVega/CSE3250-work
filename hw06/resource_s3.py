'''
These are methods using the S3 Resource API. Feel free to switch to use
the S3 Client API
'''
import boto3
import os
import tempfile
from flask import jsonify

def create_client():
    '''Create the S3 client'''   
    return boto3.client('s3')

def list_objects(bucket_name):
    '''Returns a list of objects in the bucket'''
    s3 = boto3.client('s3')
    content = s3.list_objects_v2(Bucket=bucket_name)
    files = []
    if "Contents" in content:
        for obj in content["Contents"]:
            files.append({
                "name": obj["Key"],
                "size": obj["Size"],
                "last_modified": obj["LastModified"].strftime("%Y-%m-%d %H:%M:%S")
            })
    return jsonify(files)

def upload_file_to_s3(file, bucket_name):
    s3 = create_client()
    temp_dir = tempfile.gettempdir()
    temp_path = os.path.join(temp_dir, file.filename)
    file.save(temp_path)
    if not os.path.isfile(temp_path):
        return "Invalid file"
    s3.upload_file(temp_path, bucket_name, file.filename)
    print(f"Successfully uploaded {file.filename} to s3://{bucket_name}/")
    os.remove(temp_path)
    return "Upload successful"

if __name__ == "__main__":
    bucket_name = "hw06-ryv20001-test"
    print(list_objects(bucket_name))
    folder_path = input("Enter file path").strip('""')
    upload_file_to_s3(folder_path, bucket_name)


