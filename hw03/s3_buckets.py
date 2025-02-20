'''
Allows the user to interact with the premade buckets in AWS. 
With the following fuctions they are able to upload files, 
list the objects, download them, delete them, and create a url
to gain access to an object.
'''
import os
import logging
import boto3
from botocore.exceptions import ClientError

def main_menu():
    '''
    Menu for user to decide what they want to do with the bucket
    '''
    print('The S3 Bucket Menu')
    print('Enter 1 to list the buckets')
    print('Enter 2 for backup files')
    print('Enter 3 to list all the objects in the S3 bucket')
    print('Enter 4 to download a specific object')
    print('Enter 5 to delete an object from a bucket')
    print('Enter 6 to create a pre-signed url')
    print('Enter 7 to find version of the bucket')
    print('Enter 8 to exit')

    while True:
        option = input('Enter your option number: ')
        if option.isdigit():
            option = int(option)
            if option == 1:
                list_buckets()
            elif option == 2:
                local_folder = input('Enter the file path: ')
                bucket_name = input('Enter the bucket name: ')
                upload(local_folder, bucket_name)
            elif option == 3:
                bucket_name = input('Input the name of the bucket: ')
                list_contents(bucket_name)
            elif option == 4:
                bucket_name = input('Input the name of the bucket: ')
                file_name = input('What is the name of the file: ')
                desired_path = input('Where would you like the file: ')
                get_file(bucket_name, file_name, desired_path)
            elif option == 5:
                bucket_name = input('Input the name of the bucket: ')
                file_name = input('What is the name of the file: ')
                delete_objects(bucket_name, file_name)
            elif option == 6:
                bucket_name = input('Input the name of the bucket: ')
                file_name = input('What is the name of the file: ')
                create_presigned_url(bucket_name, file_name)
            elif option == 7:
                bucket_name = input('Input the name of the bucket: ')
                file_name = input('What is the name of the file: ')
                object_version(bucket_name, file_name)
            elif option == 8:
                break
            else:
                print('invalid option')
        else:
            print('invalid option, try again')


def list_buckets():
    '''
    List the available buckets for the user
    '''
    s3 = boto3.client('s3')
    response = s3.list_buckets()
    for bucket in response['Buckets']:
        print(f' {bucket["Name"]}')

def upload(local_folder, bucket_name):
    '''
    Allows the user to upload a file from their computer to the bucket
    '''
    s3_client = boto3.client('s3')
    local_list = []
    bucket_list = []
    x = 0
    for root, not_important, files in os.walk(local_folder):
        print(not_important)
        for file_name in files:
            local_path = os.path.join(root, file_name)
            local_list.append(local_path)
            relative_path = os.path.relpath(local_path, local_folder)
            bucket_path = relative_path
            bucket_list.append(bucket_path)
            print(f'{file_name} is in the folder: {x}')
            x+=1
    print('What file would you like to add to the bucket?')
    number = int(input('choose by the number associated to the file name: '))
    s3_client.upload_file(local_list[number], bucket_name, bucket_list[number])

def list_contents(bucket_name):
    '''
    Lists the contents of the bucket to the user
    '''
    s3 = boto3.client('s3')
    content = s3.list_objects_v2(Bucket = bucket_name)
    if 'Contents' in content:
        for objects in content['Contents']:
            print(objects['Key'])
    else:
        print("There is nothing inside")

def get_file(bucket_name, file_name, desired_path):
    '''
    Gets the desired file from the bucket and downloads the file to the users PC
    '''
    s3 = boto3.client('s3')
    s3.download_file(bucket_name, file_name, desired_path)

def delete_objects(bucket_name, file_name):
    '''
    Deletes any objects that are in the bucket
    '''
    s3 = boto3.client('s3')
    s3.delete_object(Bucket = bucket_name, Key = file_name)

def create_presigned_url(bucket_name, file_name, expiration=3600):
    '''
    Generates a pre-signed url for the selected object in the selected bucket
    '''
    s3_client = boto3.client('s3')
    try:
        response = s3_client.generate_presigned_url('get_object',
                                                    Params={'Bucket': bucket_name,
                                                            'Key': file_name},
                                                    ExpiresIn=expiration)
    except ClientError as e:
        logging.error(e)
        return None
    return response

def object_version(bucket_name, file_name):
    '''
    lists version infomation of the object from the bucket
    '''
    s3 = boto3.resource('s3')
    bucket = s3.Bucket(bucket_name)
    versions = bucket.object_versions.filter(Prefix=file_name)
    for version in versions:
        print(f"VersionId: {version.id}, "
            f"LastModified: {version.last_modified}, "
            f"IsLatest: {version.is_latest}")

if __name__ == "__main__":
    main_menu()
